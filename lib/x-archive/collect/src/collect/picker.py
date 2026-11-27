"""Folder list shared by every collection source.

A site module supplies a title. This module ranks archive folders and lets
the user filter them. It does not know which site the title came from.
"""

from __future__ import annotations

import sys
from pathlib import Path


class PickerCancelled(Exception):
    """The user left the folder picker without choosing."""


def listed_matches(index, title: str, query: str, limit: int = 20):
    """Use the title ranking until the user types, then the typed-group filter."""
    if query.strip():
        return index.filter(query, limit=limit)
    return index.rank(title, limit=limit)


def load_folder_index(*, fallback: str = "a local directory"):
    """Load the archive index, or None when the package or cache is absent."""
    try:
        from archive_folders import FolderIndex
    except ImportError:
        print(
            "archive-folders is not installed, so the archive picker is unavailable.\n"
            "Install packages/archive_folders from photo-org, then run: archive-folders index",
            file=sys.stderr,
        )
        return None
    try:
        return FolderIndex.load()
    except FileNotFoundError as exc:
        print(f"{exc}\nFalling back to {fallback}.", file=sys.stderr)
        return None


def pick_folder(index, title: str, *, input=None, output=None) -> Path:
    """Interactive list. Returns the chosen directory, or raises PickerCancelled."""
    try:
        from prompt_toolkit.application import Application
        from prompt_toolkit.buffer import Buffer
        from prompt_toolkit.key_binding import KeyBindings
        from prompt_toolkit.layout import Layout
        from prompt_toolkit.layout.containers import HSplit, Window
        from prompt_toolkit.layout.controls import BufferControl, FormattedTextControl
    except ImportError as exc:
        raise PickerCancelled(
            "prompt_toolkit is not installed, so the folder picker cannot open"
        ) from exc

    state = {"query": "", "cursor": 0, "chosen": None}

    def matches():
        return listed_matches(index, title, state["query"])

    buffer = Buffer(multiline=False)

    def on_change(_buffer) -> None:
        state["query"] = buffer.text
        state["cursor"] = 0

    buffer.on_text_changed += on_change

    bindings = KeyBindings()

    @bindings.add("up")
    def _up(event) -> None:
        state["cursor"] = max(0, state["cursor"] - 1)

    @bindings.add("down")
    def _down(event) -> None:
        items = matches()
        if items:
            state["cursor"] = min(len(items) - 1, state["cursor"] + 1)

    @bindings.add("enter")
    def _enter(event) -> None:
        items = matches()
        if not items:
            return
        state["chosen"] = items[state["cursor"]]
        event.app.exit()

    @bindings.add("c-c")
    @bindings.add("c-d")
    def _cancel(event) -> None:
        event.app.exit()

    def render():
        items = matches()
        cursor = min(state["cursor"], max(len(items) - 1, 0))
        lines = [
            f"Folder for: {title}",
            "Type to filter. Up/down move. Enter saves. Ctrl-C cancels.",
            "",
        ]
        if not items:
            lines.append("(no matching folders)")
        else:
            start = 0
            if len(items) > 12:
                start = max(0, min(cursor - 4, len(items) - 12))
            for offset, item in enumerate(items[start : start + 12]):
                index_number = start + offset
                mark = ">" if index_number == cursor else " "
                lines.append(f"{mark} {item.relative_path}")
        return "\n".join(lines)

    layout = Layout(
        HSplit(
            [
                Window(FormattedTextControl(render), height=16, wrap_lines=False),
                Window(BufferControl(buffer=buffer), height=1),
            ]
        )
    )
    application = Application(
        layout=layout,
        key_bindings=bindings,
        full_screen=False,
        input=input,
        output=output,
    )
    application.run()
    chosen = state["chosen"]
    if chosen is None:
        raise PickerCancelled("folder picker cancelled")
    return Path(chosen.absolute_path)
