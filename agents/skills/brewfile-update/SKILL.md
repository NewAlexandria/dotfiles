---
name: brewfile-update
description: Update the repo Brewfile from the current Homebrew install. Use when the user asks to refresh, sync, or add newly installed packages to the Brewfile, or to reconcile Brewfile groups with what is installed now.
---

# Brewfile update

Refresh `Brewfile` from the current Homebrew install. Keep the existing blank-line groups.

## Lookup

`bin/` is not on PATH. Call the script by absolute path:

```sh
"$HOME/.dotfiles/bin/brewfile-update"
"$HOME/.dotfiles/bin/brewfile-update" groups
```

1. Run the default report. It dumps the current install to a temp file and compares packages by identity.
2. Run `groups` and read the Brewfile as blank-line blocks. A `##` heading does not start a new group unless a blank line separates it.
3. Place each **Added** package into the existing group that already holds that job.
4. Add a new group only when no existing group fits.
5. Keep **Still present** entries. A missing Homebrew receipt is not enough to drop an app that is still installed.
6. Recheck **Gone** entries for aliases and apps under another name, then remove what is actually gone and replace renamed tokens in place.
7. Leave commented historical lines unless the package is installed again; then uncomment it in its original group.
8. Do not write `Brewfile.added`, `Brewfile.removed`, `Brewfile_new`, or other dump files into the repo.

Skip `tap "homebrew/core"` and taps whose URL is a local filesystem path.

If `$HOME/.dotfiles/mac/homebrew.md` names a package, read that entry before changing how the package is used.
