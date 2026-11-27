"""Small client for oauth.reddit.com.

This app accepts the installed-client grant when the request presents the
client id and secret. The token is application-only: it can read public
posts, and it is not a user login. The password stored next to the app is
not sent.
"""

from __future__ import annotations

import base64
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from reddit_dl.credentials import Credentials

TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
API_ROOT = "https://oauth.reddit.com"
INSTALLED_GRANT = "https://oauth.reddit.com/grants/installed_client"


class RedditError(Exception):
    pass


class AuthError(RedditError):
    pass


class NotFound(RedditError):
    pass


@dataclass
class Token:
    access_token: str
    scope: str
    expires_at: float

    def __repr__(self) -> str:
        return f"Token(scope={self.scope!r}, expires_at={self.expires_at!r})"

    @property
    def expired(self) -> bool:
        return self.expires_at - 120 <= time.time()


class RedditClient:
    def __init__(self, creds: Credentials, *, refresh: bool = False, verbose: bool = False):
        self.creds = creds
        self.verbose = verbose
        self.rate_remaining: float | None = None
        self.rate_reset: float | None = None
        self._token: Token | None = None
        self._cache_path = _cache_path(creds.client_id)
        if refresh:
            self._cache_path.unlink(missing_ok=True)
        else:
            self._token = _read_cache(self._cache_path)

    def token(self) -> Token:
        if self._token is None or self._token.expired:
            self._token = self._fetch_token()
            _write_cache(self._cache_path, self._token)
        return self._token

    def get(self, path: str, params: dict | None = None):
        query = {"raw_json": "1"}
        if params:
            query.update({key: value for key, value in params.items() if value is not None})
        url = API_ROOT + path
        if query:
            url = url + "?" + urllib.parse.urlencode(query)
        retried_auth = False
        for attempt in range(4):
            current = self.token()
            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent": self.creds.user_agent,
                    "Authorization": f"Bearer {current.access_token}",
                    "Accept": "application/json",
                },
                method="GET",
            )
            try:
                with urllib.request.urlopen(request, timeout=60) as response:
                    self._note_rate(response.headers)
                    payload = response.read()
                    if self.verbose:
                        print_verbose(
                            f"GET {path} {response.status} "
                            f"remaining={self.rate_remaining}"
                        )
                    return _decode_json(payload)
            except urllib.error.HTTPError as exc:
                body = exc.read()
                if exc.code == 401 and not retried_auth:
                    retried_auth = True
                    self._token = None
                    self._cache_path.unlink(missing_ok=True)
                    continue
                if exc.code == 429 and attempt < 3:
                    self._sleep_limit(exc.headers)
                    continue
                _raise_http(exc.code, body)
            except urllib.error.URLError as exc:
                raise RedditError(f"request failed: {exc.reason}") from exc
        raise RedditError(f"gave up requesting {path}")

    def identity(self) -> dict:
        payload = self.get("/api/v1/me")
        return payload if isinstance(payload, dict) else {}

    def submission(self, post_id: str) -> dict:
        payload = self.get(f"/comments/{post_id}", {"limit": "0"})
        if not isinstance(payload, list) or not payload:
            raise RedditError(f"unexpected submission response for {post_id}")
        children = (payload[0].get("data") or {}).get("children") or []
        if not children:
            raise NotFound(post_id)
        child = children[0]
        if child.get("kind") != "t3":
            raise RedditError(f"unexpected item kind for {post_id}")
        data = child.get("data")
        if not isinstance(data, dict):
            raise RedditError(f"missing submission data for {post_id}")
        return data

    def listing(self, subreddit: str, sort: str = "new", limit: int = 25):
        subreddit = subreddit.removeprefix("r/").strip("/")
        if not subreddit or "/" in subreddit:
            raise RedditError(f"not a subreddit name: {subreddit!r}")
        if sort not in {"new", "hot", "top", "rising"}:
            raise RedditError(f"unsupported sort: {sort}")
        remaining = limit
        after = None
        while remaining > 0:
            page_size = min(100, remaining)
            params = {"limit": str(page_size), "after": after}
            payload = self.get(f"/r/{subreddit}/{sort}", params)
            if not isinstance(payload, dict):
                raise RedditError("unexpected listing response")
            data = payload.get("data") or {}
            children = data.get("children") or []
            if not children:
                return
            for child in children:
                if child.get("kind") != "t3":
                    continue
                post = child.get("data") or {}
                yield post
                remaining -= 1
                if remaining <= 0:
                    return
            after = data.get("after")
            if not after:
                return

    def _fetch_token(self) -> Token:
        form = urllib.parse.urlencode(
            {
                "grant_type": INSTALLED_GRANT,
                "device_id": "DO_NOT_TRACK_THIS_DEVICE",
            }
        ).encode()
        request = urllib.request.Request(
            TOKEN_URL,
            data=form,
            method="POST",
            headers={
                "User-Agent": self.creds.user_agent,
                "Accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": _basic(self.creds.client_id, self.creds.client_secret),
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = _decode_json(response.read())
        except urllib.error.HTTPError as exc:
            _raise_http(exc.code, exc.read())
        except urllib.error.URLError as exc:
            raise AuthError(f"token request failed: {exc.reason}") from exc
        if not isinstance(payload, dict) or "access_token" not in payload:
            error = payload.get("error") if isinstance(payload, dict) else "unreadable token response"
            raise AuthError(f"token request failed: {error}")
        expires_in = float(payload.get("expires_in") or 3600)
        return Token(
            access_token=str(payload["access_token"]),
            scope=str(payload.get("scope") or ""),
            expires_at=time.time() + expires_in,
        )

    def _note_rate(self, headers) -> None:
        remaining = headers.get("x-ratelimit-remaining")
        reset = headers.get("x-ratelimit-reset")
        if remaining is not None:
            try:
                self.rate_remaining = float(remaining)
            except ValueError:
                self.rate_remaining = None
        if reset is not None:
            try:
                self.rate_reset = float(reset)
            except ValueError:
                self.rate_reset = None
        if (
            self.rate_remaining is not None
            and self.rate_remaining < 5
            and self.rate_reset
        ):
            time.sleep(self.rate_reset + 1)

    def _sleep_limit(self, headers) -> None:
        reset = headers.get("x-ratelimit-reset") or headers.get("retry-after") or "10"
        try:
            delay = float(reset)
        except ValueError:
            delay = 10
        time.sleep(max(1.0, delay) + 1)


def print_verbose(message: str) -> None:
    import sys

    print(message, file=sys.stderr)


def _basic(client_id: str, client_secret: str) -> str:
    raw = f"{client_id}:{client_secret}".encode()
    return "Basic " + base64.b64encode(raw).decode("ascii")


def _cache_path(client_id: str) -> Path:
    digest = sha256(client_id.encode()).hexdigest()[:16]
    return Path.home() / ".cache" / "reddit-dl" / f"{digest}.json"


def _read_cache(path: Path) -> Token | None:
    try:
        data = json.loads(path.read_text())
        token = Token(
            access_token=str(data["access_token"]),
            scope=str(data.get("scope") or ""),
            expires_at=float(data["expires_at"]),
        )
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if token.expired:
        return None
    return token


def _write_cache(path: Path, token: Token) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.parent.chmod(0o700)
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(
            {
                "access_token": token.access_token,
                "scope": token.scope,
                "expires_at": token.expires_at,
            }
        )
    )
    temporary.chmod(0o600)
    temporary.replace(path)


def _decode_json(payload: bytes):
    text = payload.decode("utf-8", "replace").strip()
    if not text:
        raise RedditError("empty response")
    if text[0] not in "{[":
        raise RedditError(_html_message(text))
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RedditError(_html_message(text)) from exc
    if isinstance(data, dict) and "error" in data and "data" not in data and "access_token" not in data:
        code = data.get("error")
        message = data.get("message") or code
        if code == 404:
            raise NotFound(str(message))
        raise RedditError(f"{code}: {message}")
    return data


def _raise_http(status: int, body: bytes) -> None:
    text = body.decode("utf-8", "replace")
    if status == 404:
        raise NotFound(_html_message(text) or "not found")
    if text.lstrip().startswith(("{", "[")):
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = None
        if isinstance(data, dict):
            message = data.get("message") or data.get("error") or _html_message(text)
            if status == 401:
                raise AuthError(str(message))
            raise RedditError(f"{status}: {message}")
    message = _html_message(text)
    if status == 401:
        raise AuthError(message or "unauthorized")
    raise RedditError(f"{status}: {message}" if message else f"HTTP {status}")


def _html_message(text: str) -> str:
    import re

    blocked = re.search(r"You've been blocked by network security\.?", text)
    if blocked:
        return blocked.group(0)
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = re.sub(r"\s+", " ", plain).strip()
    return plain[:240]
