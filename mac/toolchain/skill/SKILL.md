---
name: toolchain-catalog
description: Look up this machine's agent-usable Homebrew tools with progressive disclosure. Use when writing a script, choosing a CLI, converting files, searching code, querying a database, or deciding whether a tool is already installed.
---

# Toolchain catalog

This machine has a teacher catalog of installed Brewfile tools. Do not load the whole catalog into context.

The catalog includes an installed formula or cask when an agent can run a command or launch an app. Fonts, taps, Mac App Store apps, VS Code extensions, sourced-only completions, and libraries with no command or only `*-config` helpers stay out. A Brewfile line is not enough: the command or app must be present. Casks whose apps remain in `/Applications` still count.

## Lookup

`bin/` is not on PATH by default. Call the CLI by absolute path:

```sh
"$HOME/.dotfiles/bin/toolchain" groups
"$HOME/.dotfiles/bin/toolchain" search <job>
"$HOME/.dotfiles/bin/toolchain" show <name>
```

1. Match the job with `search` or `groups`.
2. Inspect one card with `show`.
3. Follow the card, then read live `--help` for flags.

If `$HOME/.dotfiles/mac/homebrew.md` names the package, read that dictionary entry and follow it. The dictionary wins on overlap.

If search finds nothing, say what is missing. Do not install a replacement unless asked.

## What a card teaches

- the job
- when to use the tool, and when not to
- the command to run
- the few features that change the outcome
- related tools, in the order they are used
- where to read live help

The card does not copy the man page. Use only flags the live help lists.

Full protocol: `$HOME/.dotfiles/mac/toolchain/PROTOCOL.md`
