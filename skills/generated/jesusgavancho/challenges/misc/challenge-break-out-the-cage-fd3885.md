---
id: challenge-break-out-the-cage-fd3885
name: Break Out The Cage
description: Public write-up for Break Out The Cage.
category: misc
triggers: [break out the cage, general, unknown, break, out, cage]
tools: [netcat, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-041081a0c57d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Break Out The Cage

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-041081a0c57d.json` (`TECH-381589E54B0F77BA`)
**Source validation:** `imported`

## When to use

- Break Out The Cage
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [vigener-solver](https://www.guballa.de/vigenere-solver) > Dads Tasks - The RAGE...THE CAGE... THE MAN... THE LEGEND!!!! One. Revamp the website Two. Put more quotes in script Three. Buy bee pesticide Four. Help him with acting lessons Five. Teach Dad what "information security" is. In case I forget.... Mydadisghostrideraintthatcoolnocausehesonfirejokes ### ssh ==weston:Mydadisghostrideraintthatcoolnocausehesonfirejokes== (weston found in source code also question)

### 3. Documented command 3

Run the documented command 3 and inspect its output.

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: > Broadcast message from weston@national-treasure (pts/0) (Sat Aug 13 16:52:24 20 AHHHHHHH THEEEEE BEEEEESSSS!!!!!!!! (through wall)

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** `/opt/.dads_scripts/spread_the_quotes.py` `/opt/.dads_scripts/.files/.quotes`

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
> #!/usr/bin/env python
#Copyright Weston 2k20 (Dad couldnt write this with all the time in the world!)
import os
import random
lines = open("/opt/.dads_scripts/.files/.quotes").read().splitlines()
quote = random.choice(lines)
os.system("wall " + quote)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
