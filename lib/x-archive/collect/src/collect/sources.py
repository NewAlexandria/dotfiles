"""Site modules. Add a source by subclassing Source and appending SOURCES.

fetch() returns a title and an id. save() writes into the directory the
shared picker already chose. A source does not open the folder list.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from collect.dezoomify import download_image, fetch_item, looks_like_zoom
from collect.model import CollectError, Item, host_of
from collect.instagram import download_item, metadata_item
from reddit_dl.download import collection_directory, post_directory


@dataclass
class Context:
    cookies_from_browser: str | None = None
    force: bool = False


class Source:
    kind = ""

    def matches(self, url: str) -> bool:
        raise NotImplementedError

    def fetch(self, url: str, ctx: Context) -> Item:
        raise NotImplementedError

    def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
        raise NotImplementedError

    def local_directory(self, item: Item, parent: Path) -> Path:
        """Destination when the picker is skipped (-o, or no terminal)."""
        return collection_directory(parent, _label(item))


class RedditSource(Source):
    kind = "reddit"

    def matches(self, url: str) -> bool:
        host = host_of(url)
        return host == "reddit.com" or host.endswith(".reddit.com") or host == "redd.it"

    def fetch(self, url: str, ctx: Context) -> Item:
        from reddit_dl.api import RedditClient
        from reddit_dl.credentials import load_credentials
        from reddit_dl.extract import extract_assets, parse_post_id

        post = RedditClient(load_credentials()).submission(parse_post_id(url))
        if not extract_assets(post):
            raise CollectError(f"{post.get('id')} has no downloadable media")
        return Item(
            kind=self.kind,
            title=str(post.get("title") or ""),
            item_id=str(post.get("id") or "unknown"),
            post=post,
        )

    def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
        from reddit_dl.download import download_post

        if item.post is None:
            raise CollectError("reddit post metadata is missing")
        download_post(item.post, directory.parent, directory=directory, force=ctx.force)

    def local_directory(self, item: Item, parent: Path) -> Path:
        post = _label(item)
        post["subreddit"] = str((item.post or {}).get("subreddit") or "unknown")
        return post_directory(parent, post)


class DezoomifySource(Source):
    """Zoomable images from museums, libraries, and other tile viewers."""

    kind = "zoom"

    def matches(self, url: str) -> bool:
        return looks_like_zoom(url)

    def fetch(self, url: str, ctx: Context) -> Item:
        return fetch_item(url)

    def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
        download_image(url, directory, item.title)


class InstagramSource(Source):
    kind = "instagram"

    def matches(self, url: str) -> bool:
        host = host_of(url)
        return host == "instagram.com" or host.endswith(".instagram.com")

    def fetch(self, url: str, ctx: Context) -> Item:
        return metadata_item(url, ctx.cookies_from_browser)

    def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
        download_item(url, directory, ctx.cookies_from_browser)


SOURCES: list[Source] = [RedditSource(), InstagramSource(), DezoomifySource()]


def find_source(
    url: str,
    sources: list[Source] | None = None,
    *,
    zoom: bool = False,
) -> Source | None:
    """Reddit and Instagram win on their hosts. ``zoom`` catches a plain viewer page."""
    pool = SOURCES if sources is None else sources
    for source in pool:
        if source.matches(url):
            return source
    if zoom:
        for source in pool:
            if source.kind == "zoom":
                return source
    return None


def _label(item: Item) -> dict:
    return {"title": item.title, "id": item.item_id}
