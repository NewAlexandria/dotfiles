"""Unit tests that do not touch the network or the real credential file."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "collect" / "src"))
sys.path.insert(0, str(ROOT))

from reddit_dl.credentials import Credentials, CredentialsError, load_credentials, shell_exports
from reddit_dl.download import collection_directory, post_directory
from reddit_dl.extract import extract_assets, parse_post_id, safe_slug
from reddit_dl.picker import listed_matches


MATHPICS = (
    "https://old.reddit.com/r/mathpics/comments/1y5gtj5/"
    "crosssections_of_various_kinds_of/"
)


class ParseTests(unittest.TestCase):
    def test_old_reddit_comments_url(self):
        self.assertEqual(parse_post_id(MATHPICS), "1y5gtj5")

    def test_gallery_and_short_urls(self):
        self.assertEqual(parse_post_id("https://www.reddit.com/gallery/1y5gtj5"), "1y5gtj5")
        self.assertEqual(parse_post_id("https://redd.it/1y5gtj5"), "1y5gtj5")
        self.assertEqual(parse_post_id("1Y5GTJ5"), "1y5gtj5")

    def test_rejects_subreddit_url(self):
        with self.assertRaises(ValueError):
            parse_post_id("https://old.reddit.com/r/mathpics/")


class ExtractTests(unittest.TestCase):
    def test_gallery_uses_original_host(self):
        post = {
            "id": "1y5gtj5",
            "title": "Crosssections",
            "url": "https://www.reddit.com/gallery/1y5gtj5",
            "is_self": False,
            "is_video": False,
            "gallery_data": {
                "items": [
                    {"media_id": "abc"},
                    {"media_id": "gone"},
                    {"media_id": "def"},
                ]
            },
            "media_metadata": {
                "abc": {
                    "status": "valid",
                    "s": {"u": "https://preview.redd.it/abc.jpg?width=100&amp;auto=webp"},
                },
                "gone": {"status": "failed", "s": {"u": "https://preview.redd.it/gone.jpg"}},
                "def": {"status": "valid", "s": {"u": "https://preview.redd.it/def.png?width=9"}},
            },
        }
        assets = extract_assets(post)
        self.assertEqual(
            [asset.url for asset in assets],
            ["https://i.redd.it/abc.jpg", "https://i.redd.it/def.png"],
        )
        self.assertEqual(assets[0].fallback, "https://preview.redd.it/abc.jpg?width=100&auto=webp")
        self.assertEqual(assets[0].kind, "file")

    def test_crosspost_reads_parent_gallery(self):
        post = {
            "url": "https://www.reddit.com/gallery/child",
            "is_self": False,
            "crosspost_parent_list": [
                {
                    "url": "https://www.reddit.com/gallery/parent",
                    "gallery_data": {"items": [{"media_id": "aa"}]},
                    "media_metadata": {
                        "aa": {
                            "status": "valid",
                            "s": {"u": "https://i.redd.it/aa.jpg"},
                        }
                    },
                }
            ],
        }
        assets = extract_assets(post)
        self.assertEqual(assets[0].url, "https://i.redd.it/aa.jpg")
        self.assertIsNone(assets[0].fallback)

    def test_external_link_goes_to_gallery_dl(self):
        post = {
            "url": "https://imgur.com/a/abc",
            "is_self": False,
            "is_video": False,
        }
        assets = extract_assets(post)
        self.assertEqual(assets[0].kind, "external")
        self.assertEqual(assets[0].url, "https://imgur.com/a/abc")

    def test_slug_strips_path_characters(self):
        self.assertEqual(safe_slug("a/b:c"), "a b c")

    def test_post_directory_puts_id_at_the_end(self):
        path = post_directory(
            Path("reddit"),
            {
                "id": "1y5b6bi",
                "subreddit": "Orthodox_Churches_Art",
                "title": "Sculpted crosses - Romania",
            },
        )
        self.assertEqual(
            path,
            Path("reddit/r/Orthodox_Churches_Art/Sculpted crosses - Romania - 1y5b6bi"),
        )

    def test_collection_directory_sits_inside_the_chosen_folder(self):
        path = collection_directory(
            Path("/archive/architecture/Cathedrals/Orthodox_Churches"),
            {
                "id": "1y5b6bi",
                "subreddit": "Orthodox_Churches_Art",
                "title": "Sculpted crosses - Romania",
            },
        )
        self.assertEqual(
            path,
            Path(
                "/archive/architecture/Cathedrals/Orthodox_Churches/"
                "Sculpted crosses - Romania - 1y5b6bi"
            ),
        )


class _Match:
    def __init__(self, relative_path: str):
        self.relative_path = relative_path
        self.absolute_path = Path("/archive") / relative_path
        self.score = 1.0


class _FakeIndex:
    def __init__(self):
        self.ranked = [_Match("art/churches"), _Match("art/romania")]
        self.filtered = [_Match("art/churches/romania")]

    def rank(self, text, limit=20):
        self.rank_text = text
        return self.ranked[:limit]

    def filter(self, query, limit=20):
        self.filter_query = query
        return self.filtered[:limit]


class PickerTests(unittest.TestCase):
    def test_blank_query_uses_the_title_ranking(self):
        index = _FakeIndex()
        matches = listed_matches(index, "Sculpted crosses - Romania", "  ")
        self.assertEqual(index.rank_text, "Sculpted crosses - Romania")
        self.assertEqual(matches[0].relative_path, "art/churches")

    def test_typed_query_uses_the_group_filter(self):
        index = _FakeIndex()
        matches = listed_matches(index, "Sculpted crosses - Romania", "orth chur")
        self.assertEqual(index.filter_query, "orth chur")
        self.assertEqual(matches[0].relative_path, "art/churches/romania")

    def test_enter_accepts_the_top_ranked_folder(self):
        try:
            from prompt_toolkit.input import create_pipe_input
            from prompt_toolkit.output import DummyOutput
        except ImportError:
            self.skipTest("prompt_toolkit is not installed")
        from reddit_dl.picker import pick_folder

        index = _FakeIndex()
        with create_pipe_input() as pipe:
            pipe.send_text("\r")
            chosen = pick_folder(
                index,
                "Sculpted crosses - Romania",
                input=pipe,
                output=DummyOutput(),
            )
        self.assertEqual(chosen, Path("/archive/art/churches"))


class CredentialTests(unittest.TestCase):
    def test_repr_and_shell_quoting(self):
        creds = Credentials(
            client_id="id",
            client_secret="s'ecret $(uname)",
            redirect_uri="https://example.test",
            app_name="treelaw sage",
            account="bot",
            username="someone",
            password="two words",
            user_agent="macos:treelaw-sage:1.0 (by /u/someone)",
            source="/tmp/reddit.json",
        )
        text = repr(creds)
        self.assertNotIn("s'ecret", text)
        self.assertNotIn("two words", text)
        script = shell_exports(creds)
        self.assertIn("export REDDIT_CLIENT_SECRET=", script)
        completed = subprocess.run(
            [
                "bash",
                "-c",
                script
                + 'python3 -c \'import os; print(os.environ["REDDIT_CLIENT_SECRET"]); '
                + 'print(os.environ["REDDIT_PASSWORD"]); '
                + 'print(os.environ["REDDIT_USER_AGENT"])\'',
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            completed.stdout.splitlines(),
            [
                "s'ecret $(uname)",
                "two words",
                "macos:treelaw-sage:1.0 (by /u/someone)",
            ],
        )

    def test_load_selects_password_account(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "reddit.json"
            path.write_text(
                json.dumps(
                    {
                        "owner": {"username": "owner"},
                        "bot": {"username": "botuser", "password": "secret"},
                        "apps": {
                            "name": "demo app",
                            "id": "clientidclientidclient",
                            "secret": "secretsecretsecretsecretsecret",
                            "redirect_url": "https://example.test/cb",
                        },
                    }
                )
            )
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
            creds = load_credentials(path)
            self.assertEqual(creds.account, "bot")
            self.assertEqual(creds.username, "botuser")
            self.assertEqual(creds.user_agent, "macos:demo-app:1.0 (by /u/botuser)")
            owner = load_credentials(path, "owner")
            self.assertEqual(owner.account, "owner")
            self.assertEqual(owner.password, "")
            with self.assertRaises(CredentialsError):
                load_credentials(path, "missing")


if __name__ == "__main__":
    unittest.main()
