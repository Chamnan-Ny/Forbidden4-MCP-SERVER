---
id: challenge-upgrade-to-fully-interactive-tty-61b800
name: upgrade to fully interactive tty
description: After connecting to the target shell with reverse shell, it's recommended to make the shell to be more elegant. The commands below make our shell even more perfect.
category: pwn
triggers: [upgrade to fully interactive tty, general, unknown, upgrade, fully, interactive, tty]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-40a82a467351
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# upgrade to fully interactive tty

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-40a82a467351.json` (`TECH-A1DD2EDD1F97FB66`)
**Source validation:** `imported`

## When to use

- upgrade to fully interactive tty
- general
- Unknown

## Steps

### 1. Upgrade

After connecting to the target shell with reverse shell, it's recommended to make the shell to be more elegant. The commands below make our shell even more perfect.

```bash
python3 -c 'import pty; pty.spawn("/bin/bash")'
# or
python -c 'import pty; pty.spawn("/bin/bash")'
# or
python2 -c 'import pty; pty.spawn("/bin/bash")'
# or
SHELL=/bin/bash script -q /dev/null
```

### 2. Upgrade (command 2)

After connecting to the target shell with reverse shell, it's recommended to make the shell to be more elegant. The commands below make our shell even more perfect.

```bash
Ctrl+z
stty raw -echo;fg
Enter x2
export TERM=xterm
```

## Placeholders to review

`SHELL`, `TERM`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
