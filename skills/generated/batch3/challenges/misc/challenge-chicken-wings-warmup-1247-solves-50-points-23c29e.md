---
id: challenge-chicken-wings-warmup-1247-solves-50-points-23c29e
name: Chicken Wings (warmup, 1247 solves, 50 points)
description: The file does not have an extension. Opening it up in notepad looks interesting. Using file on the file says we have Unicode text, UTF-8 text, with no line terminators. Online decoders don't seem to like this code. I tried converting to binary then to ascii with no success. The description hints at wingdings font. Found a wingdings online converter https://lingojam.com/WingdingsTranslator and got the flag.
category: misc
triggers: [chicken wings warmup 1247 solves 50 points, general, unknown, chicken, wings, warmup, solves, points]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-80e6dece40fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Chicken Wings (warmup, 1247 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-80e6dece40fb.json` (`TECH-00DE6681EE321384`)
**Source validation:** `imported`

## When to use

- Chicken Wings (warmup, 1247 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

The file does not have an extension. Opening it up in notepad looks interesting. Using file on the file says we have Unicode text, UTF-8 text, with no line terminators. Online decoders don't seem to like this code. I tried converting to binary then to ascii with no success. The description hints at wingdings font. Found a wingdings online converter https://lingojam.com/WingdingsTranslator and got the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
