"""Reddit's entry to the shared folder picker.

The list itself lives in collect.picker. Importing it here keeps
``reddit-dl download`` on the same picker every other source uses.
"""

from collect.picker import PickerCancelled, listed_matches, load_folder_index, pick_folder

__all__ = [
    "PickerCancelled",
    "listed_matches",
    "load_folder_index",
    "pick_folder",
]
