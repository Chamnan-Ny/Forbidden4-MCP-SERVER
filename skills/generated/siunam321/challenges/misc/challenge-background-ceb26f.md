---
id: challenge-background-ceb26f
name: Background (80c20b)
description: Public nahamcon ctf 2022 write-up for Background.
category: misc
triggers: [background, general, nahamcon ctf 2022]
tools: [netcat, cyberchef]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-074d5ac2f5ed
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Background

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-074d5ac2f5ed.json` (`TECH-1052C966A16D6219`)
**Source validation:** `imported`

## When to use

- Background
- general
- NahamCon CTF 2022

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
console.log(%d == (%d + 1));
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
d = 1 // Set d is 1

console.log(d == (d + 1)); // 1 is not equal to 2 (1 + 1)

false // Output:
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
