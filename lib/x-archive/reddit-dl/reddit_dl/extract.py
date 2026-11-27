"""Pick downloadable files out of a Reddit submission object."""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from urllib.parse import urlparse

_FILE_HOSTS = {"i.redd.it", "preview.redd.it", "i.reddituploads.com"}
_POST_ID = re.compile(
    r"(?:https?://)?(?:"
    r"(?:(?:old|www|new|np|m|np)\.)?reddit\.com/"
    r"(?:(?:r|u|user)/[^/?#]+/)?"
    r"(?:comments|gallery)/([a-z0-9]+)"
    r"|redd\.it/([a-z0-9]+)"
    r")",
    re.IGNORECASE,
)
_BARE_ID = re.compile(r"^[a-z0-9]{3,12}$", re.IGNORECASE)
_UNSAFE = re.compile(r'[\x00-\x1f\\/:*?"<>|]+')


@dataclass(frozen=True)
class Asset:
    """One downloadable thing on a post.

    kind is "file" (HTTP GET), "external" (gallery-dl), or "ytdlp".
    fallback is tried when the primary URL is refused.
    """

    kind: str
    url: str
    label: str
    fallback: str | None = None


def parse_post_id(value: str) -> str:
    text = value.strip()
    match = _POST_ID.search(text)
    if match:
        return (match.group(1) or match.group(2)).lower()
    if _BARE_ID.fullmatch(text):
        return text.lower()
    raise ValueError(f"not a Reddit post URL or id: {value}")


def safe_slug(value: str, limit: int = 70) -> str:
    text = _UNSAFE.sub(" ", value or "")
    text = re.sub(r"\s+", " ", text).strip().rstrip(".")
    text = text[:limit].strip() or "post"
    return text


def extract_assets(post: dict) -> list[Asset]:
    """Return gallery images, a single hosted file, video, or external links."""
    media = post
    parents = post.get("crosspost_parent_list") or []
    if parents:
        media = parents[-1]
    assets = list(_assets_from_media(media))
    return _dedupe(assets)


def _assets_from_media(media: dict) -> list[Asset]:
    url = html.unescape(str(media.get("url") or ""))
    host = _host(url)

    if host in _FILE_HOSTS:
        primary, fallback = _direct_file(url)
        return [Asset("file", primary, _label_from_url(primary), fallback)]

    gallery = media.get("gallery_data")
    if isinstance(gallery, dict) and gallery.get("items"):
        return _gallery(media, gallery)

    if media.get("is_video"):
        return _video(media)

    metadata = media.get("media_metadata")
    if isinstance(metadata, dict) and metadata:
        embedded = _metadata_items(metadata, label_prefix="embed")
        if embedded:
            return embedded

    if url and not media.get("is_self") and not _is_reddit_page(url):
        return [Asset("external", url, "external")]
    return []


def _gallery(media: dict, gallery: dict) -> list[Asset]:
    metadata = media.get("media_metadata") or {}
    assets: list[Asset] = []
    for item in gallery.get("items") or []:
        media_id = str(item.get("media_id") or "")
        data = metadata.get(media_id) or {}
        if data.get("status") != "valid":
            continue
        source = data.get("s") or {}
        raw = source.get("u") or source.get("gif") or source.get("mp4")
        if not raw:
            continue
        primary, fallback = _direct_file(html.unescape(str(raw)))
        assets.append(Asset("file", primary, media_id or _label_from_url(primary), fallback))
    return assets


def _metadata_items(metadata: dict, label_prefix: str) -> list[Asset]:
    assets: list[Asset] = []
    for media_id, data in metadata.items():
        if not isinstance(data, dict) or data.get("status") != "valid":
            continue
        source = data.get("s") or {}
        raw = source.get("u") or source.get("gif") or source.get("mp4")
        if not raw:
            continue
        raw = html.unescape(str(raw))
        if "//external" in raw:
            assets.append(Asset("external", raw.split("?", 1)[0], str(media_id)))
            continue
        primary, fallback = _direct_file(raw)
        assets.append(Asset("file", primary, str(media_id) or label_prefix, fallback))
    return assets


def _video(media: dict) -> list[Asset]:
    video = _dig(media, "secure_media", "reddit_video") or _dig(
        media, "preview", "reddit_video_preview"
    )
    if not isinstance(video, dict):
        url = html.unescape(str(media.get("url") or ""))
        if url:
            return [Asset("ytdlp", url, "video")]
        return []
    fallback = video.get("fallback_url")
    fallback_url = html.unescape(str(fallback)).split("?", 1)[0] if fallback else None
    dash = video.get("dash_url")
    if dash:
        return [Asset("ytdlp", html.unescape(str(dash)), "video", fallback_url)]
    if fallback_url:
        return [Asset("file", fallback_url, "video")]
    return []


def _direct_file(url: str) -> tuple[str, str | None]:
    """Prefer the original i.redd.it file over the preview rendition."""
    raw = html.unescape(url)
    primary = raw.split("?", 1)[0].replace("://preview.redd.it/", "://i.redd.it/", 1)
    fallback = raw if raw != primary else None
    return primary, fallback


def _dedupe(assets: list[Asset]) -> list[Asset]:
    seen: set[str] = set()
    unique: list[Asset] = []
    for asset in assets:
        if asset.url in seen:
            continue
        seen.add(asset.url)
        unique.append(asset)
    return unique


def _host(url: str) -> str:
    return (urlparse(url).hostname or "").lower()


def _is_reddit_page(url: str) -> bool:
    host = _host(url)
    return host == "redd.it" or host.endswith(".reddit.com") or host == "reddit.com"


def _label_from_url(url: str) -> str:
    path = urlparse(url).path.rstrip("/")
    name = path.rsplit("/", 1)[-1]
    return name or "file"


def _dig(obj: dict, *keys: str):
    current = obj
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current
