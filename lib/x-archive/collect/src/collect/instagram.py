"""Instagram carousels through gallery-dl. No second login client."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

from collect.model import CollectError, Item

_LOGIN_HINT = (
    "Instagram sent gallery-dl to a login page. "
    "Rerun with --cookies-from-browser safari (or chrome, or firefox)."
)


def metadata_item(url: str, cookies_from_browser: str | None) -> Item:
    items = parse_dump(run_gallery_dl(["--dump-json", url], cookies_from_browser).stdout)
    if not items:
        raise CollectError("gallery-dl returned no Instagram metadata")
    return item_from_metadata(items)


def download_item(url: str, directory: Path, cookies_from_browser: str | None) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    run_gallery_dl(["-D", str(directory), "--sleep-request", "1", url], cookies_from_browser)


def item_from_metadata(items: list[dict]) -> Item:
    first = items[0]
    shortcode = str(first.get("post_shortcode") or first.get("shortcode") or "post")
    caption = str(first.get("description") or "").strip()
    title = caption or str(first.get("username") or "instagram")
    return Item(kind="instagram", title=title, item_id=shortcode)


def parse_dump(stdout: str) -> list[dict]:
    text = stdout.strip()
    if not text:
        return []
    if text[0] == "[":
        data = json.loads(text)
        return [item for item in data if isinstance(item, dict)] if isinstance(data, list) else []
    found: list[dict] = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] not in "{[":
            continue
        data = json.loads(line)
        if isinstance(data, dict):
            found.append(data)
        elif isinstance(data, list):
            found.extend(item for item in data if isinstance(item, dict))
    return found


def is_login_wall(text: str) -> bool:
    lowered = text.lower()
    return (
        "redirect to login" in lowered
        or "login page" in lowered
        or "login required" in lowered
        or "use browser cookies" in lowered
    )


def run_gallery_dl(args: list[str], cookies_from_browser: str | None) -> subprocess.CompletedProcess[str]:
    executable = shutil.which("gallery-dl")
    if executable is None:
        raise CollectError("gallery-dl is not on PATH")
    command = [executable]
    if cookies_from_browser:
        command.extend(["--cookies-from-browser", cookies_from_browser])
    command.extend(args)
    completed = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
        env=_scrubbed_env(),
    )
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise error_from_gallery_dl(detail, completed.returncode)
    return completed


def error_from_gallery_dl(detail: str, returncode: int) -> CollectError:
    if is_login_wall(detail):
        return CollectError(_LOGIN_HINT)
    return CollectError(detail or f"gallery-dl exited {returncode}")


def _scrubbed_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("REDDIT_")}
