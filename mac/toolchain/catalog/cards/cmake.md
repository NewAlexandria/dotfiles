# cmake

Group: Build
Command: `cmake`

## Job

Configure and build a CMake project.

## When to use

- Reach for it when the repo has CMakeLists.txt.
- Do not mix an in-source build into a clean tree.

## Features that matter

- `cmake -S . -B build` configures.
- `cmake --build build` compiles.

## Related tools

Read in this order: `cmake`, then `llvm`.

## Live help

`cmake --help`
