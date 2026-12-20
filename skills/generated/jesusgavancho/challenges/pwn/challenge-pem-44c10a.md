---
id: challenge-pem-44c10a
name: pem
description: First of all, you need to format the PEM file to make the John to recognize it. Crack the hash.
category: pwn
triggers: [pem, general, unknown]
tools: [file, john]
artifacts: [.pem, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-ab311346dcc3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pem

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-ab311346dcc3.json` (`TECH-3E28E0757676968F`)
**Source validation:** `imported`

## When to use

- pem
- general
- Unknown

## Steps

### 1. Decrypt

First of all, you need to format the PEM file to make the John to recognize it. Crack the hash.

```bash
pem2john example.pem > hash.txt
```

### 2. Decrypt (command 2)

First of all, you need to format the PEM file to make the John to recognize it. Crack the hash.

```bash
john --wordlist=wordlist.txt hash.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
