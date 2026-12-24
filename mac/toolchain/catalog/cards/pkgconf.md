# pkgconf

Group: Build
Command: `pkgconf`

## Job

Read compiler and linker flags from pkgconf.

## When to use

- Reach for it when a build needs library flags from .pc files.
- Do not invent library names; query pkgconf.

## Features that matter

- `pkgconf --libs --cflags <lib>` prints flags.

## Related tools

Read in this order: `pkgconf`.

## Live help

`pkgconf --help`
