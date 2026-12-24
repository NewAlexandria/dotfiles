"""Zoomable museum and archive images through the Dezoomify v3 CLI."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from collect.model import CollectError, Item, host_of
from reddit_dl.extract import safe_slug

_INSTALL = (
    "dezoomify-cli is not on PATH. Install the Dezoomify v3 CLI with: "
    "brew install dezoomify-cli"
)
_EXECUTABLES = ("dezoomify-cli", "dezoomify")

_TITLE_KEYS = (
    "title",
    "name",
    "label",
    "page_title",
    "manifest_title",
    "canvas_title",
    "image_title",
    "pageTitle",
    "manifestTitle",
    "imageTitle",
)

_GENERIC_NAMES = {"info.json", "manifest.json", "imageproperties.xml"}


def looks_like_zoom(url: str) -> bool:
    """True when the address itself is a zoomable image description."""
    host = host_of(url)
    if host == "artsandculture.google.com" or host.endswith(".artsandculture.google.com"):
        return True
    text = url.strip()
    if "://" not in text:
        text = "https://" + text
    parsed = urlparse(text)
    path = parsed.path.lower()
    query = parsed.query.lower()
    if "info.json" in path or path.endswith(".dzi"):
        return True
    if "/iiif/" in f"{path}/" or path.rstrip("/").endswith("/iiif"):
        return True
    if "manifest" in path and (path.endswith(".json") or "/manifest/" in f"{path}/"):
        return True
    if "imageproperties.xml" in path or "tilegroup" in path:
        return True
    if "fif=" in query:
        return True
    return False


def fetch_item(url: str) -> Item:
    # The CLI has no metadata-only mode: --json still saves an image.
    # The folder list uses the address, then one download writes the file.
    return Item(kind="zoom", title=title_from_url(url), item_id=address_id(url))


def download_image(url: str, directory: Path, title: str) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    outfile = directory / f"{safe_slug(title)}.jpg"
    run_dezoomify(download_args(url, outfile))


def download_args(url: str, outfile: Path) -> list[str]:
    return ["--largest", "--retries", "5", "--overwrite", "--json", url, str(outfile)]


def title_from_events(events: list, url: str) -> str:
    for event in events:
        title = _title_in(event)
        if title:
            return title
    return title_from_url(url)


def title_from_url(url: str) -> str:
    text = url.strip()
    if "://" not in text:
        text = "https://" + text
    parts = [part for part in urlparse(text).path.split("/") if part]
    while parts and parts[-1].lower() in _GENERIC_NAMES:
        parts.pop()
    name = parts[-1] if parts else (host_of(url) or "zoom")
    name = re.sub(r"\.(dzi|json|xml|jpe?g|png)$", "", name, flags=re.IGNORECASE)
    name = name.replace("_", " ").replace("-", " ").strip()
    return name or "zoom"


def address_id(url: str) -> str:
    return hashlib.sha256(url.strip().encode()).hexdigest()[:10]


def parse_events(stdout: str) -> list:
    text = stdout.strip()
    if not text:
        return []
    if text[0] == "[":
        data = json.loads(text)
        return data if isinstance(data, list) else []
    events = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] not in "{[":
            continue
        data = json.loads(line)
        if isinstance(data, list):
            events.extend(data)
        else:
            events.append(data)
    return events


def prefer_executable(available: set[str]) -> str | None:
    for name in _EXECUTABLES:
        if name in available:
            return name
    return None


def resolve_executable() -> str | None:
    for name in _EXECUTABLES:
        found = shutil.which(name)
        if found:
            return found
    return None


def run_dezoomify(args: list[str]) -> subprocess.CompletedProcess[str]:
    executable = resolve_executable()
    if executable is None:
        raise CollectError(_INSTALL)
    completed = subprocess.run(
        [executable, *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "").strip()
        raise CollectError(detail or f"dezoomify exited {completed.returncode}")
    return completed


def _title_in(value, depth: int = 0) -> str:
    if depth > 6:
        return ""
    if isinstance(value, dict):
        for key in _TITLE_KEYS:
            text = _as_text(value.get(key))
            if text:
                return text
        for nested in value.values():
            text = _title_in(nested, depth + 1)
            if text:
                return text
    elif isinstance(value, list):
        for nested in value:
            text = _title_in(nested, depth + 1)
            if text:
                return text
    return ""


def _as_text(value) -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        for item in value:
            text = _as_text(item)
            if text:
                return text
    if isinstance(value, dict):
        for item in value.values():
            text = _as_text(item)
            if text:
                return text
    return ""
