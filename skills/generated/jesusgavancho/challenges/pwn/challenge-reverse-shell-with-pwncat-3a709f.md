---
id: challenge-reverse-shell-with-pwncat-3a709f
name: reverse shell with pwncat
description: It can be downloaded from here. For listening from remote connection, run the following command.
category: pwn
triggers: [reverse shell with pwncat, general, unknown, reverse, shell, pwncat]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-4616fe86c9a3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# reverse shell with pwncat

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-4616fe86c9a3.json` (`TECH-162AF1C5B075DAA5`)
**Source validation:** `imported`

## When to use

- reverse shell with pwncat
- general
- Unknown

## Steps

### 1. Commands

After reverse connecting, we can execute commands either local or remote.

```bash
# Switch between Local and Remote shell
Ctrl+D

# Upload a file to target machine (e.g. upload example.txt from local to remote)
(local) upload ./example.txt /tmp/example.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
