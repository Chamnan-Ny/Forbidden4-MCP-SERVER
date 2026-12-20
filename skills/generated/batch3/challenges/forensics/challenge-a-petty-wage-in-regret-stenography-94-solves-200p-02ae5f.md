---
id: challenge-a-petty-wage-in-regret-stenography-94-solves-200p-02ae5f
name: A Petty Wage in Regret (stenography, 94 solves, 200p)
description: The jpg file has obvious distortion which usually means there is another file hidden inside.
category: forensics
triggers: [a petty wage in regret stenography 94 solves 200p, file_recovery, 2023 pointer overflow, petty, wage, regret, stenography, solves]
tools: [file, exiftool]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-c4f9a6c7ed7a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# A Petty Wage in Regret (stenography, 94 solves, 200p)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-c4f9a6c7ed7a.json` (`TECH-F930874F7287C421`)
**Source validation:** `imported`

## When to use

- A Petty Wage in Regret (stenography, 94 solves, 200p)
- file_recovery
- 2023 Pointer Overflow

## Steps

### 1. Task analysis

The jpg file has obvious distortion which usually means there is another file hidden inside.

### 2. Solution

Through trial and error I finally got the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
