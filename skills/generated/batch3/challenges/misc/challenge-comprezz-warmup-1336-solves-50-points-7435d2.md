---
id: challenge-comprezz-warmup-1336-solves-50-points-7435d2
name: Comprezz (warmup, 1336 solves, 50 points)
description: I was able to unzip the file with 7zip without doing anything to the file extension. The unzipped file does not have an extension. Use file to see it's a text file. Change the extension to .txt and open the text file to get the flag.
category: misc
triggers: [comprezz warmup 1336 solves 50 points, general, unknown, comprezz, warmup, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-dab3aac99dc2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Comprezz (warmup, 1336 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-dab3aac99dc2.json` (`TECH-B91C24F4541631EB`)
**Source validation:** `imported`

## When to use

- Comprezz (warmup, 1336 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

I was able to unzip the file with 7zip without doing anything to the file extension. The unzipped file does not have an extension. Use file to see it's a text file. Change the extension to .txt and open the text file to get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
