# Toolchain card template

The generator fills one card per installed, agent-usable package. Keep the card short. Teach the job. Leave flags to live help.

## Grouping rules

- If the Brewfile already has a real section heading, keep that heading and the packages under it.
- Treat `## ??` as ungrouped. Reclassify those packages by job. Do not invent a group named `??`.
- Group by job, not by `brew` / `cask` / `mas`.
- Keep a toolchain together even when the Brewfile splits it, for example `ffmpeg` with `yt-dlp`.
- Prefer the most capable installed tool for a job, and say so on the card.
- If [`mac/homebrew.md`](../homebrew.md) already has a named entry, the generated card points at that entry and does not rewrite it.
- Drop a package from the catalog when there is nothing an agent can do with it.
- Drop a package when its command or app is not installed.

Real headings in the current Brewfile include `hardware`, `database`, `Terminal Utils`, `Terminal Layout`, `Transfer`, `Browsers`, `Chat`, `Virtualization`, `Network`, `auth`, and `Git`. Fonts and VS Code blocks are not agent groups.

## Card

```markdown
# <package>

Group: <group>
Command: `<command>`

## Job

<one or two sentences: what this tool is for on this machine>

## When to use

- Reach for it when <situation>
- Prefer `<better>` when <situation>, if a stronger installed tool exists
- Leave it alone when <situation>

## Features that matter

- <feature that changes the outcome>
- <feature that changes the outcome>

## Related tools

Read in this order: `<first>`, then `<next>`.

## Live help

`<command> --help`

## Dictionary

Read [`mac/homebrew.md`](../homebrew.md) entry `<package>` and follow it.
```

Omit the Dictionary section when `mac/homebrew.md` has no entry for the package.

Omit Prefer lines when no stronger installed tool exists.

## What not to put on a card

- `brew info` summaries, install dates, token/kind/status fields
- homepage dumps
- install commands
- full flag lists
- VS Code extension notes
- library sonames
