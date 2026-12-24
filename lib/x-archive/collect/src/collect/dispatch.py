"""Turn a URL into a destination folder. The picker does not depend on the site."""

from __future__ import annotations

from pathlib import Path

from collect.model import Item, host_of
from collect.sources import find_source
from reddit_dl.download import collection_directory


def site_of(url: str) -> str:
    """Return the source kind, or ``""`` when no module handles the URL."""
    source = find_source(url)
    return source.kind if source else ""


def choose_directory(
    item: Item,
    *,
    out: Path | None,
    folder_index,
    interactive: bool,
    pick,
    source=None,
) -> Path:
    """Pick once for any source. ``-o`` and a non-terminal run skip the list."""
    if source is None:
        source = find_source_by_kind(item.kind)
    label = {"title": item.title, "id": item.item_id}
    if out is None and interactive and folder_index is not None:
        chosen = Path(pick(folder_index, item.title))
        return collection_directory(chosen, label)
    parent = out if out is not None else Path(item.kind or "collect")
    return source.local_directory(item, parent)


def find_source_by_kind(kind: str):
    from collect.sources import SOURCES

    for source in SOURCES:
        if source.kind == kind:
            return source
    raise LookupError(kind)


__all__ = ["choose_directory", "host_of", "site_of"]
