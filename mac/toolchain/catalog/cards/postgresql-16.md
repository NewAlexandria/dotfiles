# postgresql@16

Group: database
Command: `$(brew --prefix postgresql@16)/bin/psql`

## Job

Query PostgreSQL with psql.

## When to use

- Reach for it when the project uses Postgres.
- Do not assume psql is on PATH; Homebrew Postgres is often keg-only.

## Features that matter

- Run the Command on this card; Homebrew often keeps psql off PATH.
- `\dt` lists tables.

## Related tools

Read in this order: `postgresql@16`, then `datagrip`.

## Live help

`psql --help`
