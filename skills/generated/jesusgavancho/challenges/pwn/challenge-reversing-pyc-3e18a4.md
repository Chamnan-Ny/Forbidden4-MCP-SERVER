---
id: challenge-reversing-pyc-3e18a4
name: reversing pyc
description: uncompyle6 is a PYC decompiler. We can install easily using pip. Then decompile the pyc file.
category: pwn
triggers: [reversing pyc, general, unknown, reversing, pyc]
tools: [python, file, uncompyle6]
artifacts: [.pyc]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5a8aebd9c521
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# reversing pyc

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5a8aebd9c521.json` (`TECH-A4FA00445D00395F`)
**Source validation:** `imported`

## When to use

- reversing pyc
- general
- Unknown

## Steps

### 1. Decompile

uncompyle6 is a PYC decompiler. We can install easily using pip. Then decompile the pyc file.

```bash
pip install uncompyle6
```

### 2. Decompile (command 2)

uncompyle6 is a PYC decompiler. We can install easily using pip. Then decompile the pyc file.

```bash
uncompyle6 example.pyc
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
