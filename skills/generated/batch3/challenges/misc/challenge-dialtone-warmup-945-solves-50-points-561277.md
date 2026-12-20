---
id: challenge-dialtone-warmup-945-solves-50-points-561277
name: Dialtone (warmup, 945 solves, 50 points)
description: The file is a .wav with a long string of dial tone sounds. I ran the .wav through a DTMF Tones Detector and got the following string of numbers: 13040004482820197714705083053746380382743933853520408575731743622366387462228661894777288573 This is obviously not alphabet substitution (a-z, 1-26). Not sure what it is. Used a dialtone decoder from github to see if the results were the same and they were. Did some googling and found that the big integer can be the issue. Convert the BigInt number to hex using Big number converter then from hex in CyberChef.
category: misc
triggers: [dialtone warmup 945 solves 50 points, encoding, unknown, dialtone, warmup, solves, points]
tools: [file, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-f17ac826a0a6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Dialtone (warmup, 945 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-f17ac826a0a6.json` (`TECH-BC8140E929D46CBA`)
**Source validation:** `imported`

## When to use

- Dialtone (warmup, 945 solves, 50 points)
- encoding
- Unknown

## Steps

### 1. Solution

The file is a .wav with a long string of dial tone sounds. I ran the .wav through a DTMF Tones Detector and got the following string of numbers: 13040004482820197714705083053746380382743933853520408575731743622366387462228661894777288573 This is obviously not alphabet substitution (a-z, 1-26). Not sure what it is. Used a dialtone decoder from github to see if the results were the same and they were. Did some googling and found that the big integer can be the issue. Convert the BigInt number to h

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
