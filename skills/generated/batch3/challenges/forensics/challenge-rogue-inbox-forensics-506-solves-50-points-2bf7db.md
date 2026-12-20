---
id: challenge-rogue-inbox-forensics-506-solves-50-points-2bf7db
name: Rogue Inbox (forensics, 506 solves, 50 points)
description: The file is a csv file that I opened in excel. Searching for debra brings you to the section where someone changes her password then makes a bunch of rules. At the end of each rule is a letter for the flag.
category: forensics
triggers: [rogue inbox forensics 506 solves 50 points, general, unknown, rogue, inbox, forensics, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-59d82d84608e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Rogue Inbox (forensics, 506 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-59d82d84608e.json` (`TECH-F41F3A0AC70603B7`)
**Source validation:** `imported`

## When to use

- Rogue Inbox (forensics, 506 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

The file is a csv file that I opened in excel. Searching for debra brings you to the section where someone changes her password then makes a bunch of rules. At the end of each rule is a letter for the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
