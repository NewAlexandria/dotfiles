"""Load the Reddit app file at ~/.ssh/zak.dir/reddit.json.

The shell entry point prints `export` lines for `source env.sh`. It refuses
a terminal, so running this module by hand does not dump secrets onto the screen.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CREDENTIALS = Path.home() / ".ssh" / "zak.dir" / "reddit.json"


class CredentialsError(Exception):
    pass


@dataclass(frozen=True)
class Credentials:
    client_id: str
    client_secret: str
    redirect_uri: str
    app_name: str
    account: str
    username: str
    password: str
    user_agent: str
    source: str

    def __repr__(self) -> str:
        return (
            "Credentials("
            f"app={self.app_name!r}, account={self.account!r}, "
            f"username={self.username!r}, source={self.source!r})"
        )


def default_credentials_path() -> Path:
    override = os.environ.get("REDDIT_CREDENTIALS")
    if override:
        return Path(override).expanduser()
    return DEFAULT_CREDENTIALS


def load_credentials(path: Path | None = None, account: str | None = None) -> Credentials:
    """Read the app file. Account defaults to the only entry that has a password."""
    file_path = path or default_credentials_path()
    if not file_path.is_file():
        raise CredentialsError(f"credentials file not found: {file_path}")
    mode = file_path.stat().st_mode
    if mode & 0o077:
        print(
            f"warning: {file_path} is readable by group or others",
            file=sys.stderr,
        )
    try:
        data = json.loads(file_path.read_text())
    except json.JSONDecodeError as exc:
        raise CredentialsError(f"invalid JSON in {file_path}: {exc}") from exc
    if not isinstance(data, dict):
        raise CredentialsError(f"expected an object in {file_path}")
    app = data.get("apps")
    if not isinstance(app, dict):
        raise CredentialsError("credentials file has no 'apps' object")
    client_id = str(app.get("id") or "")
    client_secret = str(app.get("secret") or "")
    if not client_id or not client_secret:
        raise CredentialsError("apps.id and apps.secret are required")
    account_name, account_data = _select_account(data, account or os.environ.get("REDDIT_ACCOUNT"))
    username = str(account_data.get("username") or "")
    if not username:
        raise CredentialsError(f"account {account_name!r} has no username")
    app_name = str(app.get("name") or "reddit-dl")
    return Credentials(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=str(app.get("redirect_url") or ""),
        app_name=app_name,
        account=account_name,
        username=username,
        password=str(account_data.get("password") or ""),
        user_agent=_user_agent(app_name, username),
        source=str(file_path),
    )


def shell_exports(creds: Credentials) -> str:
    """Bash/zsh `export` lines. Quoted so values are not split or expanded."""
    values = {
        "REDDIT_CREDENTIALS": creds.source,
        "REDDIT_ACCOUNT": creds.account,
        "REDDIT_CLIENT_ID": creds.client_id,
        "REDDIT_CLIENT_SECRET": creds.client_secret,
        "REDDIT_REDIRECT_URI": creds.redirect_uri,
        "REDDIT_APP_NAME": creds.app_name,
        "REDDIT_USERNAME": creds.username,
        "REDDIT_PASSWORD": creds.password,
        "REDDIT_USER_AGENT": creds.user_agent,
    }
    return "".join(f"export {key}={shlex.quote(value)}\n" for key, value in values.items())


def _select_account(data: dict, name: str | None) -> tuple[str, dict]:
    accounts = {
        key: value
        for key, value in data.items()
        if isinstance(value, dict) and "username" in value
    }
    if not accounts:
        raise CredentialsError("no accounts with a username in credentials file")
    if name:
        if name not in accounts:
            choices = ", ".join(sorted(accounts))
            raise CredentialsError(f"unknown account {name!r}; choices: {choices}")
        return name, accounts[name]
    with_password = [key for key, value in accounts.items() if value.get("password")]
    if len(with_password) == 1:
        key = with_password[0]
        return key, accounts[key]
    if len(accounts) == 1:
        key = next(iter(accounts))
        return key, accounts[key]
    choices = ", ".join(sorted(accounts))
    raise CredentialsError(f"set REDDIT_ACCOUNT; choices: {choices}")


def _user_agent(app_name: str, username: str) -> str:
    app = re.sub(r"\s+", "-", app_name.strip()) or "reddit-dl"
    return f"macos:{app}:1.0 (by /u/{username})"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    isatty = getattr(sys.stdout, "isatty", None)
    if isatty is None or isatty():
        print("source env.sh to load credentials into the shell", file=sys.stderr)
        return 1
    account = args[0] if args and args[0] else None
    try:
        creds = load_credentials(account=account)
    except CredentialsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(shell_exports(creds))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
