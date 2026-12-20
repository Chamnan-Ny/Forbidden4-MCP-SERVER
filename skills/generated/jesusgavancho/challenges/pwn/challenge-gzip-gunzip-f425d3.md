---
id: challenge-gzip-gunzip-f425d3
name: gzip gunzip
description: Public write-up for gzip gunzip.
category: pwn
triggers: [gzip gunzip, general, unknown, gzip, gunzip]
tools: []
artifacts: [.txt, .gz]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-6e20a4202f0d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# gzip gunzip

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-6e20a4202f0d.json` (`TECH-2C54A7B1785670C6`)
**Source validation:** `imported`

## When to use

- gzip gunzip
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
gzip example.txt
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
gzip -d example.txt.gz
gunzip example.txt.gz
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
