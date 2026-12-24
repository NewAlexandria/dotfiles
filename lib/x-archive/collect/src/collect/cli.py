"""Front door for Reddit, Instagram, and later collection sources."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from collect.dispatch import choose_directory, host_of
from collect.model import CollectError
from collect.picker import PickerCancelled, load_folder_index, pick_folder
from collect.sources import SOURCES, Context, find_source


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        return collect_urls(
            args.urls,
            out=args.out,
            cookies_from_browser=args.cookies_from_browser,
            force=args.force,
            dry_run=args.dry_run,
            zoom=args.zoom,
            interactive=_interactive(),
        )
    except CollectError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except PickerCancelled as exc:
        print(str(exc), file=sys.stderr)
        return 130
    except KeyboardInterrupt:
        return 130
    except BrokenPipeError:
        return 0


def collect_urls(
    urls: list[str],
    *,
    out: Path | None = None,
    cookies_from_browser: str | None = None,
    force: bool = False,
    dry_run: bool = False,
    zoom: bool = False,
    interactive: bool = False,
    folder_index=None,
    pick=None,
    sources=None,
) -> int:
    """Fetch each URL, choose one folder, then let that source write files."""
    active = SOURCES if sources is None else sources
    ctx = Context(cookies_from_browser=cookies_from_browser, force=force)
    if pick is None:
        pick = pick_folder
    if folder_index is None and out is None and interactive:
        folder_index = load_folder_index(fallback="a local directory")
        if folder_index is None:
            print("saving under a local directory", file=sys.stderr)

    failures = 0
    wrote = 0
    for url in urls:
        source = find_source(url, active, zoom=zoom)
        if source is None:
            print(f"error: {url}: no collector for {host_of(url) or url}", file=sys.stderr)
            failures += 1
            continue
        try:
            item = source.fetch(url, ctx)
            directory = choose_directory(
                item,
                out=out,
                folder_index=folder_index,
                interactive=interactive,
                pick=pick,
                source=source,
            )
        except CollectError as exc:
            print(f"error: {url}: {exc}", file=sys.stderr)
            failures += 1
            continue
        except PickerCancelled as exc:
            print(str(exc), file=sys.stderr)
            return 130
        print(directory)
        if dry_run:
            wrote += 1
            continue
        source.save(url, item, directory, ctx)
        wrote += 1
    if wrote == 0:
        return 2 if failures else 0
    return 1 if failures else 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="collect",
        description="Save a Reddit, Instagram, or zoomable archive image into a chosen folder.",
    )
    parser.add_argument("urls", nargs="+", help="Post or zoomable-image URL")
    parser.add_argument(
        "-o",
        "--out",
        type=Path,
        default=None,
        help="Skip the folder picker and write under this directory",
    )
    parser.add_argument(
        "--cookies-from-browser",
        default=None,
        help="Browser whose Instagram cookies gallery-dl should use (safari, chrome, firefox)",
    )
    parser.add_argument(
        "--zoom",
        action="store_true",
        help="Treat a viewer page as a zoomable museum or archive image",
    )
    parser.add_argument("--force", action="store_true", help="Replace Reddit files that already exist")
    parser.add_argument("--dry-run", action="store_true", help="Choose a folder and do not download")
    return parser


def _interactive() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()
