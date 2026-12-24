"""Command line for the Reddit app harness and gallery downloader."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from reddit_dl import __version__
from reddit_dl.api import NotFound, RedditClient, RedditError
from reddit_dl.credentials import CredentialsError, load_credentials
from reddit_dl.download import collection_directory, download_post, post_directory
from reddit_dl.extract import extract_assets, parse_post_id
from reddit_dl.picker import PickerCancelled, load_folder_index, pick_folder


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (RedditError, CredentialsError, ValueError, PickerCancelled) as exc:
        if isinstance(exc, PickerCancelled):
            print(str(exc), file=sys.stderr)
            return 130
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    except BrokenPipeError:
        return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="reddit-dl",
        description=(
            "Read public Reddit posts with your app's OAuth token and "
            "download image sets. Reddit-hosted files are fetched directly. "
            "Links on other sites are passed to gallery-dl."
        ),
    )
    parser.add_argument("--version", action="version", version=f"reddit-dl {__version__}")
    parser.add_argument(
        "--credentials",
        type=Path,
        default=None,
        help="App JSON file (default: ~/.ssh/zak.dir/reddit.json or $REDDIT_CREDENTIALS)",
    )
    parser.add_argument(
        "--account",
        default=None,
        help="Account key inside the JSON file (default: the entry that has a password)",
    )
    parser.add_argument("--verbose", action="store_true", help="Log API status lines to stderr")
    sub = parser.add_subparsers(dest="command", required=True)

    auth = sub.add_parser("auth", help="Request an app token and call /api/v1/me")
    auth.add_argument("--refresh", action="store_true", help="Ignore the cached token")
    auth.set_defaults(func=_cmd_auth)

    post = sub.add_parser("post", help="Show a post's title and media URLs")
    post.add_argument("url", help="Post URL or base36 id")
    post.set_defaults(func=_cmd_post)

    download = sub.add_parser("download", help="Download a post's images")
    download.add_argument("urls", nargs="+", help="Post URLs or ids")
    download.add_argument(
        "-o",
        "--out",
        type=Path,
        default=None,
        help="Skip the archive picker and write under this directory (default in scripts: ./reddit)",
    )
    download.add_argument("--force", action="store_true", help="Replace files that already exist")
    download.add_argument(
        "--no-gallery-dl",
        action="store_true",
        help="Write external URLs to external.json instead of calling gallery-dl",
    )
    download.add_argument(
        "--dry-run",
        action="store_true",
        help="Print media URLs and do not write files",
    )
    download.set_defaults(func=_cmd_download)

    listing = sub.add_parser("listing", help="List posts in a subreddit")
    listing.add_argument("subreddit", help="Subreddit name, with or without r/")
    listing.add_argument(
        "--sort",
        default="new",
        choices=("new", "hot", "top", "rising"),
    )
    listing.add_argument("--limit", type=int, default=25)
    listing.set_defaults(func=_cmd_listing)
    return parser


def _client(args: argparse.Namespace, *, refresh: bool = False) -> RedditClient:
    creds = load_credentials(args.credentials, args.account)
    return RedditClient(creds, refresh=refresh, verbose=args.verbose)


def _cmd_auth(args: argparse.Namespace) -> int:
    client = _client(args, refresh=args.refresh)
    me = client.identity()
    token = client.token()
    name = me.get("name")
    identity = f"u/{name}" if name else "application-only"
    print(f"identity: {identity}")
    print(f"account: {client.creds.account}")
    print(f"user_agent: {client.creds.user_agent}")
    print(f"scope: {token.scope or '(none)'}")
    print(f"expires_at: {int(token.expires_at)}")
    if client.rate_remaining is not None:
        print(f"rate_limit_remaining: {client.rate_remaining}")
    return 0


def _cmd_post(args: argparse.Namespace) -> int:
    client = _client(args)
    post = client.submission(parse_post_id(args.url))
    _print_post(post)
    return 0


def _cmd_download(args: argparse.Namespace) -> int:
    client = _client(args)
    folder_index = None
    if args.out is None and _interactive():
        folder_index = load_folder_index(fallback="./reddit")
        if folder_index is None:
            print("saving under ./reddit", file=sys.stderr)
    failures = 0
    wrote = 0
    for url in args.urls:
        try:
            post = client.submission(parse_post_id(url))
        except NotFound as exc:
            print(f"error: {url}: {exc}", file=sys.stderr)
            failures += 1
            continue
        assets = extract_assets(post)
        directory = _download_directory(args, post, folder_index)
        print(directory)
        if not assets:
            print("  (no downloadable media)")
            failures += 1
            continue
        if args.dry_run:
            for index, asset in enumerate(assets, start=1):
                print(f"  {index:02}  {asset.kind}  {asset.url}")
            continue
        result = download_post(
            post,
            directory.parent,
            directory=directory,
            force=args.force,
            use_gallery_dl=not args.no_gallery_dl,
        )
        wrote += 1
        for path in result.saved:
            print(f"  saved {path.name}")
        for path in result.skipped:
            print(f"  skip  {path.name}")
        if result.external:
            print(f"  external {len(result.external)}")
    if args.dry_run:
        return 1 if failures else 0
    if wrote == 0:
        return 2
    return 1 if failures else 0


def _cmd_listing(args: argparse.Namespace) -> int:
    if args.limit < 1 or args.limit > 1000:
        raise RedditError("--limit must be between 1 and 1000")
    client = _client(args)
    for post in client.listing(args.subreddit, args.sort, args.limit):
        permalink = post.get("permalink") or f"/comments/{post.get('id')}/"
        url = "https://www.reddit.com" + str(permalink)
        if post.get("is_gallery"):
            kind = "gallery"
        elif post.get("is_video"):
            kind = "video"
        elif post.get("is_self"):
            kind = "self"
        else:
            kind = "link"
        title = str(post.get("title") or "").replace("\t", " ").replace("\n", " ")
        print(f"{url}\t{kind}\t{title}")
    return 0


def _interactive() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


def _download_directory(args: argparse.Namespace, post: dict, folder_index) -> Path:
    if args.out is not None:
        return post_directory(args.out, post)
    if folder_index is None:
        return post_directory(Path("reddit"), post)
    chosen = pick_folder(folder_index, str(post.get("title") or ""))
    return collection_directory(chosen, post)


def _print_post(post: dict) -> None:
    assets = extract_assets(post)
    print(post.get("title") or "")
    print(
        f"r/{post.get('subreddit')}  {post.get('id')}  "
        f"{len(assets)} media  https://www.reddit.com{post.get('permalink') or ''}"
    )
    if not assets:
        print("(no downloadable media)")
        return
    for index, asset in enumerate(assets, start=1):
        print(f"{index:02}  {asset.kind:8}  {asset.url}")
