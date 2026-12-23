# jq

Group: Terminal Utils
Command: `jq`

## Job

Parse, filter, and rewrite JSON.

## When to use

- Reach for it whenever a command returns JSON.
- Do not parse JSON with regex or ad-hoc Python if jq can do the filter.

## Features that matter

- `-r` prints raw strings.
- `-c` prints compact JSON.
- `.[]` iterates arrays.

## Related tools

Read in this order: `jq`, then `ijq`, then `python-yq`.

## Live help

`jq --help`
