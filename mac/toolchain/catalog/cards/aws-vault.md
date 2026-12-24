# aws-vault

Group: Cloud
Command: `aws-vault`

## Job

Run AWS commands with credentials from aws-vault.

## When to use

- Reach for it when AWS keys live in aws-vault profiles.
- Do not print secret keys.

## Features that matter

- `aws-vault list` shows profiles.
- `aws-vault exec <profile> -- aws ...` runs a command.

## Related tools

Read in this order: `aws-vault`, then `awscli`.

## Live help

`aws-vault --help`
