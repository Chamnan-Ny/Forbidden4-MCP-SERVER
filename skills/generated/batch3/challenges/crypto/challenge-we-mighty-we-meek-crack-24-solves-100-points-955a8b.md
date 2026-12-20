---
id: challenge-we-mighty-we-meek-crack-24-solves-100-points-955a8b
name: We Mighty, We Meek (crack, 24 solves, 100 points)
description: Crack the password for the excel file and find the flag.
category: crypto
triggers: [we mighty we meek crack 24 solves 100 points, aes, 2023 pointer overflow, mighty, meek, crack, solves, points]
tools: [file, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-fe0cada1e368
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# We Mighty, We Meek (crack, 24 solves, 100 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-fe0cada1e368.json` (`TECH-1730DABFBE203812`)
**Source validation:** `imported`

## When to use

- We Mighty, We Meek (crack, 24 solves, 100 points)
- aes
- 2023 Pointer Overflow

## Steps

### 1. Enumeration

This was a tough challenge and very much a collaborative effort to solve. We changed the extension to .xlsx and tried opening in Excel. It worked but the file is password protected. While researching Microsoft password protected files we found office2john.py. We used office2john.py to hash the excel file. crack1.xlsx:$office$201310000025616912a7246e4f68e941d6c46fc6e08a4832260c3a993eaaef1546b8089d588fbe8*94d51fe5b72f73d422fba69b6f32fa32e363aa5c94ba41b4f86e821a04a21774 We found the encryption meta Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
