# awscli

Group: Cloud
Command: `aws`

## Job

Call AWS APIs from the shell.

## When to use

- Reach for it when the job is S3, IAM, Lambda, or another AWS API.
- Do not invent resource names; list them first.

## Features that matter

- `aws sts get-caller-identity` checks credentials.
- `--output json` keeps results parseable.
- `--query` filters with JMESPath.

## Related tools

Read in this order: `awscli`, then `aws-sam-cli`.

## Live help

`aws help`
