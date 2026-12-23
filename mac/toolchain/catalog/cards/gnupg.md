# gnupg

Group: auth
Command: `gpg`

## Job

Encrypt, sign, and inspect OpenPGP keys.

## When to use

- Reach for gpg when a job needs a signature or encrypted file.
- Do not export secret keys.

## Features that matter

- `gpg --list-keys` shows public keys.
- `gpg --verify` checks a signature.

## Related tools

Read in this order: `gnupg`, then `gpg-suite`, then `git-secret`.

## Live help

`gpg --help`
