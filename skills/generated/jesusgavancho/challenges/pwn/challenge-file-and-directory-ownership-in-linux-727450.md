---
id: challenge-file-and-directory-ownership-in-linux-727450
name: file and directory ownership in linux
description: We can give ownership of file/directory to specific both use and group at the same time.
category: pwn
triggers: [file and directory ownership in linux, general, unknown, file, directory, ownership, linux]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-cf8b274a41b1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# file and directory ownership in linux

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-cf8b274a41b1.json` (`TECH-9952EC157BD6C17E`)
**Source validation:** `imported`

## When to use

- file and directory ownership in linux
- general
- Unknown

## Steps

### 1. Change Ownership to Specific User&Group

We can give ownership of file/directory to specific both use and group at the same time.

```bash
chown : 
chown : 
# -R: Recursive
chown -R :
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
