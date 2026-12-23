# llvm

Group: Build
Command: `$(brew --prefix llvm)/bin/clang`

## Job

Compile with the Homebrew LLVM toolchain.

## When to use

- Reach for it when the project needs Homebrew clang rather than Apple clang.
- Do not replace the system compiler unless the project asks.

## Features that matter

- Homebrew LLVM is keg-only; use `$(brew --prefix llvm)/bin/clang`.

## Related tools

Read in this order: `llvm`, then `cmake`.

## Live help

`clang --help`
