"""Host dispatch and the shared folder choice. No live site calls."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT.parent / "reddit-dl"))

from collect.cli import collect_urls
from collect.dezoomify import address_id, download_args, prefer_executable, title_from_events, title_from_url
from collect.dispatch import choose_directory, site_of
from collect.instagram import error_from_gallery_dl, is_login_wall, item_from_metadata, parse_dump
from collect.model import Item
from collect.sources import Context, Source, find_source


class SiteTests(unittest.TestCase):
    def test_reddit_hosts(self):
        self.assertEqual(site_of("https://www.reddit.com/r/conspiracy/comments/1y6dq5n/x/"), "reddit")
        self.assertEqual(site_of("https://old.reddit.com/r/mathpics/comments/1y5gtj5/x/"), "reddit")
        self.assertEqual(site_of("https://redd.it/1y6dq5n"), "reddit")

    def test_instagram_hosts(self):
        self.assertEqual(site_of("https://www.instagram.com/p/SHORTCODE/"), "instagram")
        self.assertEqual(site_of("instagram.com/reel/SHORTCODE/"), "instagram")

    def test_other_host_is_unknown(self):
        self.assertEqual(site_of("https://example.com/post/1"), "")

    def test_zoom_descriptors_match_and_reddit_still_wins(self):
        self.assertEqual(site_of("https://example.org/iiif/painting/info.json"), "zoom")
        self.assertEqual(site_of("https://library.example/tiles/page.dzi"), "zoom")
        self.assertEqual(site_of("https://maps.example/img?FIF=/photo.tif"), "zoom")
        self.assertEqual(
            site_of("https://www.reddit.com/r/museum/comments/abc123/info.json"),
            "reddit",
        )
        self.assertIsNone(find_source("https://museum.example/viewer/123"))
        zoom = find_source("https://museum.example/viewer/123", zoom=True)
        self.assertIsNotNone(zoom)
        self.assertEqual(zoom.kind, "zoom")
        reddit = find_source("https://redd.it/1y6dq5n", zoom=True)
        self.assertEqual(reddit.kind, "reddit")


class ZoomTitleTests(unittest.TestCase):
    def test_manifest_title_beats_the_url(self):
        url = "https://example.org/iiif/painting/info.json"
        title = title_from_events([{"kind": "metadata", "manifest_title": "Portrait of a lady"}], url)
        self.assertEqual(title, "Portrait of a lady")

    def test_url_fallback_skips_generic_filename(self):
        self.assertEqual(title_from_url("https://example.org/iiif/painting/info.json"), "painting")
        self.assertEqual(title_from_url("https://library.example/tiles/altar.dzi"), "altar")

    def test_address_id_is_stable(self):
        url = "https://example.org/iiif/painting/info.json"
        self.assertEqual(address_id(url), address_id(url))
        self.assertEqual(len(address_id(url)), 10)

    def test_save_uses_the_v3_cli_flags(self):
        args = download_args("https://example.org/iiif/painting/info.json", Path("/tmp/out/painting.jpg"))
        self.assertEqual(
            args,
            [
                "--largest",
                "--retries",
                "5",
                "--overwrite",
                "--json",
                "https://example.org/iiif/painting/info.json",
                "/tmp/out/painting.jpg",
            ],
        )

    def test_installed_cli_is_preferred(self):
        self.assertEqual(prefer_executable({"dezoomify", "dezoomify-cli"}), "dezoomify-cli")
        self.assertEqual(prefer_executable({"dezoomify"}), "dezoomify")
        self.assertIsNone(prefer_executable(set()))


class MetadataTests(unittest.TestCase):
    def test_caption_and_shortcode(self):
        item = item_from_metadata(
            [{"description": "trench rehearsal", "post_shortcode": "AbC123", "username": "someone"}]
        )
        self.assertEqual(item.title, "trench rehearsal")
        self.assertEqual(item.item_id, "AbC123")

    def test_username_when_caption_is_empty(self):
        item = item_from_metadata([{"description": "  ", "username": "someone", "shortcode": "Zz9"}])
        self.assertEqual(item.title, "someone")
        self.assertEqual(item.item_id, "Zz9")

    def test_json_lines(self):
        raw = '{"post_shortcode":"Aa"}\n{"post_shortcode":"Aa","num":2}\n'
        self.assertEqual(len(parse_dump(raw)), 2)

    def test_login_wall_message(self):
        self.assertTrue(is_login_wall("HTTP redirect to login page (https://www.instagram.com/accounts/login/)"))
        self.assertFalse(is_login_wall("downloaded 3 files"))
        message = str(error_from_gallery_dl("HTTP redirect to login page", 4))
        self.assertIn("--cookies-from-browser safari", message)
        self.assertIn("chrome", message)
        self.assertIn("firefox", message)


class DestinationTests(unittest.TestCase):
    def test_picker_uses_the_title_and_names_the_collection(self):
        seen = {}

        def pick(index, title):
            seen["title"] = title
            seen["index"] = index
            return Path("/archive/architecture/Cathedrals")

        item = Item(kind="instagram", title="Revealed the line was a trench", item_id="1y6dq5n")
        directory = choose_directory(
            item,
            out=None,
            folder_index="the-index",
            interactive=True,
            pick=pick,
        )
        self.assertEqual(seen["title"], "Revealed the line was a trench")
        self.assertEqual(seen["index"], "the-index")
        self.assertEqual(
            directory,
            Path("/archive/architecture/Cathedrals/Revealed the line was a trench - 1y6dq5n"),
        )

    def test_out_skips_the_picker(self):
        def pick(*_args):
            raise AssertionError("picker should not run")

        item = Item(
            kind="reddit",
            title="Crosssections",
            item_id="1y5gtj5",
            post={"subreddit": "mathpics"},
        )
        directory = choose_directory(
            item,
            out=Path("/tmp/out"),
            folder_index="the-index",
            interactive=True,
            pick=pick,
        )
        self.assertEqual(
            directory,
            Path("/tmp/out/r/mathpics/Crosssections - 1y5gtj5"),
        )

    def test_collect_downloads_into_the_picked_folder(self):
        saved = {}

        class FakeInstagram(Source):
            kind = "instagram"

            def matches(self, url: str) -> bool:
                return "instagram.com" in url

            def fetch(self, url: str, ctx: Context) -> Item:
                self_ctx = ctx
                saved["cookies"] = self_ctx.cookies_from_browser
                return Item(kind="instagram", title="trench rehearsal", item_id="AbC123")

            def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
                saved["url"] = url
                saved["directory"] = directory

        def pick(_index, title):
            self.assertEqual(title, "trench rehearsal")
            return Path("/archive/design")

        code = collect_urls(
            ["https://www.instagram.com/p/AbC123/"],
            cookies_from_browser="safari",
            interactive=True,
            folder_index="index",
            pick=pick,
            sources=[FakeInstagram()],
        )
        self.assertEqual(code, 0)
        self.assertEqual(saved["cookies"], "safari")
        self.assertEqual(
            saved["directory"],
            Path("/archive/design/trench rehearsal - AbC123"),
        )

    def test_reddit_picker_does_not_nest_the_subreddit(self):
        saved = {}

        class FakeReddit(Source):
            kind = "reddit"

            def matches(self, url: str) -> bool:
                return "reddit.com" in url

            def fetch(self, url: str, ctx: Context) -> Item:
                return Item(
                    kind="reddit",
                    title="Revealed the line was a trench",
                    item_id="1y6dq5n",
                    post={
                        "id": "1y6dq5n",
                        "title": "Revealed the line was a trench",
                        "subreddit": "conspiracy",
                    },
                )

            def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
                saved["directory"] = directory
                saved["id"] = item.item_id

        code = collect_urls(
            ["https://www.reddit.com/r/conspiracy/comments/1y6dq5n/x/"],
            interactive=True,
            folder_index="index",
            pick=lambda _index, title: Path("/archive/news"),
            sources=[FakeReddit()],
        )
        self.assertEqual(code, 0)
        self.assertEqual(saved["id"], "1y6dq5n")
        self.assertEqual(
            saved["directory"],
            Path("/archive/news/Revealed the line was a trench - 1y6dq5n"),
        )

    def test_a_new_source_reuses_the_same_picker(self):
        saved = {}

        class GallerySource(Source):
            kind = "gallery"

            def matches(self, url: str) -> bool:
                return "gallery.example" in url

            def fetch(self, url: str, ctx: Context) -> Item:
                return Item(kind="gallery", title="stone crosses", item_id="set1")

            def save(self, url: str, item: Item, directory: Path, ctx: Context) -> None:
                saved["directory"] = directory
                saved["title_seen_by_picker"] = item.title

        seen = {}

        def pick(_index, title):
            seen["title"] = title
            return Path("/archive/art/churches")

        code = collect_urls(
            ["https://gallery.example/sets/1"],
            interactive=True,
            folder_index="index",
            pick=pick,
            sources=[GallerySource()],
        )
        self.assertEqual(code, 0)
        self.assertEqual(seen["title"], "stone crosses")
        self.assertEqual(
            saved["directory"],
            Path("/archive/art/churches/stone crosses - set1"),
        )

    def test_unknown_host_does_not_download(self):
        code = collect_urls(["https://example.com/a"], interactive=False, sources=[])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
