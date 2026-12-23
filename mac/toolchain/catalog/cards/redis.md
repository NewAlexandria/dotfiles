# redis

Group: Virtualization
Command: `redis-cli`

## Job

Query the local Redis service.

## When to use

- Reach for redis-cli when the project uses Redis.
- Do not run FLUSHALL or unbounded deletes.

## Features that matter

- `redis-cli ping` checks the service.
- `SCAN` is safer than `KEYS`.

## Related tools

Read in this order: `redis`.

## Live help

`redis-cli --help`
