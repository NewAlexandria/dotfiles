"""Save a submission's images, and hand external hosts to gallery-dl."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

from reddit_dl.api import RedditError
from reddit_dl.extract import Asset, extract_assets, safe_slug

_BROWSER_UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


class DownloadResult:
    def __init__(self, directory: Path):
        self.directory = directory
        self.saved: list[Path] = []
        self.skipped: list[Path] = []
        self.external: list[str] = []


def post_directory(dest: Path, post: dict) -> Path:
    subreddit = safe_slug(str(post.get("subreddit") or "unknown"), 40)
    return dest / "r" / subreddit / _collection_name(post)


def collection_directory(parent: Path, post: dict) -> Path:
    """Place the collection inside a chosen archive folder, without r/<subreddit>."""
    return parent / _collection_name(post)


def _collection_name(post: dict) -> str:
    title = safe_slug(str(post.get("title") or "post"), 70)
    post_id = post.get("id") or "unknown"
    return f"{title} - {post_id}"


def download_post(
    post: dict,
    dest: Path,
    *,
    directory: Path | None = None,
    force: bool = False,
    use_gallery_dl: bool = True,
    dry_run: bool = False,
) -> DownloadResult:
    directory = directory or post_directory(dest, post)
    assets = extract_assets(post)
    result = DownloadResult(directory)
    if dry_run:
        return result
    directory.mkdir(parents=True, exist_ok=True)
    _write_json(directory / "post.json", post)

    files = [asset for asset in assets if asset.kind == "file"]
    videos = [asset for asset in assets if asset.kind == "ytdlp"]
    external = [asset for asset in assets if asset.kind == "external"]

    for index, asset in enumerate(files, start=1):
        path = _file_path(directory, index, asset.url)
        saved = _download_file(asset, path, force=force)
        (result.saved if saved else result.skipped).append(path)

    for index, asset in enumerate(videos, start=1):
        path = directory / f"video-{index:02}.mp4"
        saved = _download_video(asset, path, force=force)
        (result.saved if saved else result.skipped).append(path)

    if external:
        urls = [asset.url for asset in external]
        result.external.extend(urls)
        if use_gallery_dl:
            _run_gallery_dl(urls, directory)
        else:
            _write_json(directory / "external.json", urls)
    return result


def _download_file(asset: Asset, dest: Path, *, force: bool) -> bool:
    if dest.exists() and dest.stat().st_size > 0 and not force:
        return False
    urls = [asset.url]
    if asset.fallback:
        urls.append(asset.fallback)
    last_error: Exception | None = None
    for url in urls:
        try:
            _stream(url, dest)
            return True
        except (RedditError, urllib.error.URLError, OSError) as exc:
            last_error = exc
            partial = dest.with_name(dest.name + ".part")
            partial.unlink(missing_ok=True)
    raise RedditError(f"download failed for {asset.label}: {last_error}")


def _download_video(asset: Asset, dest: Path, *, force: bool) -> bool:
    if dest.exists() and dest.stat().st_size > 0 and not force:
        return False
    if force:
        dest.unlink(missing_ok=True)
    exe = shutil.which("yt-dlp")
    if exe and asset.kind == "ytdlp":
        cmd = [
            exe,
            "--no-playlist",
            "--no-progress",
            "-o",
            str(dest),
            asset.url,
        ]
        completed = subprocess.run(cmd, env=_scrubbed_env(), check=False)
        if completed.returncode == 0 and dest.exists() and dest.stat().st_size > 0:
            return True
    if asset.fallback:
        _stream(asset.fallback, dest)
        return True
    if exe is None:
        raise RedditError("yt-dlp is not on PATH, and this video has no direct file")
    raise RedditError(f"yt-dlp failed for {asset.url}")


def _run_gallery_dl(urls: list[str], dest: Path) -> None:
    exe = shutil.which("gallery-dl")
    if exe is None:
        _write_json(dest / "external.json", urls)
        raise RedditError(
            "gallery-dl is not on PATH; external URLs were written to external.json"
        )
    cmd = [exe, "-D", str(dest), "--sleep-request", "1", *urls]
    completed = subprocess.run(cmd, env=_scrubbed_env(), check=False)
    if completed.returncode != 0:
        raise RedditError(f"gallery-dl exited {completed.returncode}")


def _stream(url: str, dest: Path) -> None:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": _BROWSER_UA,
            "Accept": "*/*",
            "Referer": "https://www.reddit.com/",
        },
    )
    partial = dest.with_name(dest.name + ".part")
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            content_type = response.headers.get("Content-Type", "")
            if "text/html" in content_type:
                raise RedditError(f"image host returned HTML for {url}")
            with partial.open("wb") as handle:
                while True:
                    chunk = response.read(1 << 16)
                    if not chunk:
                        break
                    handle.write(chunk)
        if partial.stat().st_size <= 0:
            raise RedditError(f"empty file from {url}")
        partial.replace(dest)
    except Exception:
        partial.unlink(missing_ok=True)
        raise


def _file_path(directory: Path, index: int, url: str) -> Path:
    suffix = Path(urlparse(url).path).suffix.lower()
    if suffix not in {".jpg", ".jpeg", ".png", ".gif", ".webp", ".mp4", ".gifv"}:
        suffix = ".jpg"
    return directory / f"{index:02}{suffix}"


def _write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(path)


def _scrubbed_env() -> dict[str, str]:
    """Keep the app secret out of gallery-dl and yt-dlp's environment."""
    return {key: value for key, value in os.environ.items() if not key.startswith("REDDIT_")}
