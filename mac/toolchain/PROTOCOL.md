# Toolchain protocol

This machine has a catalog of agent-usable Homebrew tools. Use it before writing a script, guessing a command, or installing a package.

Do not load the whole catalog into context. Match the job, inspect one card, then read live help.

## Lookup

`bin/` is not on PATH by default. Call the lookup CLI by absolute path:

```sh
"$HOME/.dotfiles/bin/toolchain" groups
"$HOME/.dotfiles/bin/toolchain" search <job>
"$HOME/.dotfiles/bin/toolchain" show <name>
```

1. `groups` lists job groups and the tools in each.
2. `search` takes a job in ordinary words and returns matching names with one-line jobs.
3. `show` returns one teacher card.

If `search` finds nothing, say what is missing. Do not install a replacement unless asked.

## Teacher card

Each card says:

- the job the tool is for
- when to reach for it, and when not to
- the command to run
- the few features that change the outcome
- related tools in the same group, in the order they are used
- where to read live help

Follow the card. Then run the tool's `--help`, `man` page, or app docs for flags. The card does not copy the man page. Use only flags the live help lists.

## Named dictionary

[`mac/homebrew.md`](../homebrew.md) is the curated dictionary. Add a package there only when it is named. Write each entry by hand. A curated package stays uninstalled until asked.

When a generated card names a dictionary entry, read that entry and follow it. The dictionary wins on overlap.

## What the catalog covers

Include an installed Brewfile formula or cask when an agent can run a command or launch an app. That includes tools such as `brogue`, `figlet`, and `starship`.

Keep these out:

- fonts, taps, Mac App Store apps, and VS Code extensions
- sourced-only completions such as `bash-completion` and `ruby-completion`
- libraries that expose no command, or only `*-config` helpers

A Brewfile line is not proof the tool is installed. The catalog includes a tool only after the generator finds its command or app. Casks whose apps remain in `/Applications` still count, even without a current Homebrew receipt.
