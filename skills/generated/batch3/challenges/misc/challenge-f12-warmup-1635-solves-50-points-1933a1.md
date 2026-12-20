---
id: challenge-f12-warmup-1635-solves-50-points-1933a1
name: f12 (warmup, 1635 solves, 50 points)
description: You start the instance and click on the url to start the challenge. It is a button that gives you the flag. It flashes in a popup box so quickly that you can't see it. Looking at the source code you find a reference to /capture_the_flag.html Copy that into the url and you are at another page with a green button that doesn't seem to do anything. Look at the source code to find the flag.
category: misc
triggers: [f12 warmup 1635 solves 50 points, general, unknown, f12, warmup, solves, points]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-7eac65d561c2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# f12 (warmup, 1635 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-7eac65d561c2.json` (`TECH-7FAF92A13E6B22BA`)
**Source validation:** `imported`

## When to use

- f12 (warmup, 1635 solves, 50 points)
- general
- Unknown

## Steps

### 1. Solution

You start the instance and click on the url to start the challenge. It is a button that gives you the flag. It flashes in a popup box so quickly that you can't see it. Looking at the source code you find a reference to /capture_the_flag.html Copy that into the url and you are at another page with a green button that doesn't seem to do anything. Look at the source code to find the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
