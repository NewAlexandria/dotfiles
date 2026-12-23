# openjdk

Group: Language runtimes
Command: `java`

## Job

Run Java tools from the Homebrew JDK.

## When to use

- Reach for it when `java` on PATH is missing or the project needs this JDK.
- Do not assume `/usr/bin/java` is a full JDK.

## Features that matter

- Homebrew OpenJDK is keg-only; use `$(brew --prefix openjdk)/bin/java` when PATH misses it.

## Related tools

Read in this order: `openjdk`, then `maven`, then `gradle`, then `visualvm`.

## Live help

`java -help`
