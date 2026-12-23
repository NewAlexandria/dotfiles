# Toolchain catalog

This machine has a catalog of agent-usable Homebrew tools. Do not load the whole catalog into context.

Before writing a script, guessing a command, or installing a package:

1. `"$HOME/.dotfiles/bin/toolchain" search <job>` or `"$HOME/.dotfiles/bin/toolchain" groups`
2. `"$HOME/.dotfiles/bin/toolchain" show <name>` for one teacher card
3. Run that tool's live `--help`, `man` page, or app docs for flags

If `$HOME/.dotfiles/mac/homebrew.md` has a named entry, read that entry and follow it. If search finds nothing, say what is missing. Do not install a replacement unless asked.

Protocol: `$HOME/.dotfiles/mac/toolchain/PROTOCOL.md`
