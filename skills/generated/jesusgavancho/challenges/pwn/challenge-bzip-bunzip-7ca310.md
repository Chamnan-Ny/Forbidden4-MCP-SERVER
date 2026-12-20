---
id: challenge-bzip-bunzip-7ca310
name: bzip bunzip
description: Public write-up for bzip bunzip.
category: pwn
triggers: [bzip bunzip, general, unknown, bzip, bunzip]
tools: []
artifacts: [.txt, .bz2]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-97e91f086f4f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# bzip bunzip

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-97e91f086f4f.json` (`TECH-D1EE6C5AEB557373`)
**Source validation:** `imported`

## When to use

- bzip bunzip
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
bzip2 example.txt
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
bzip2 -d example.txt.bz2
bunzip2 example.txt.bz2
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
