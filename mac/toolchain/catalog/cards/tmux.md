# tmux

Group: Terminal Layout
Command: `tmux`

## Job

Keep a persistent terminal session that can be reattached.

## When to use

- Reach for it when a long job must survive the current turn.
- Do not start tmux for a command that can finish in this session.

## Features that matter

- `tmux new -d` starts detached.
- `tmux capture-pane` reads output later.

## Related tools

Read in this order: `tmux`, then `cmux`.

## Live help

`tmux -h`
