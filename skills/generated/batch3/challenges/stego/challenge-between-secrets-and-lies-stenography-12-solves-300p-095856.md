---
id: challenge-between-secrets-and-lies-stenography-12-solves-300p-095856
name: Between Secrets and Lies (stenography, 12 solves, 300p)
description: There are obvious colored pixels in the bottom right corner.
category: stego
triggers: [between secrets and lies stenography 12 solves 300p, lsb_extraction, 2023 pointer overflow, between, secrets, lies, stenography, solves]
tools: [strings, binwalk, exiftool, zsteg, foremost]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-f397ab478e5a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Between Secrets and Lies (stenography, 12 solves, 300p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-f397ab478e5a.json` (`TECH-CA997BF4073FB955`)
**Source validation:** `imported`

## When to use

- Between Secrets and Lies (stenography, 12 solves, 300p)
- lsb_extraction
- 2023 Pointer Overflow

## Steps

### 1. Task analysis

There are obvious colored pixels in the bottom right corner.

### 2. Solution

Used stegonline to extract the LSB. It took a lot of trial and error but finally got the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
