"""Values shared by the front door and the site modules."""

from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlparse


class CollectError(Exception):
    pass


@dataclass(frozen=True)
class Item:
    kind: str
    title: str
    item_id: str
    post: dict | None = None


def host_of(url: str) -> str:
    text = url.strip()
    if "://" not in text:
        text = "https://" + text
    host = (urlparse(text).hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host
