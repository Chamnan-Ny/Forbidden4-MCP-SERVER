---
id: challenge-objective-5-open-hid-lock-5f88af
name: Objective 5 – Open HID Lock
description: Open the HID lock in the Workshop. Talk to Bushy Evergreen near the talk tracks for hints on this challenge. You may also visit Fitzy Shortstack in the kitchen for tips.
category: misc
triggers: [objective 5 open hid lock, general, sans holiday hack challenge 2020, objective, open, hid, lock]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2020-08371c75fe60
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objective 5 – Open HID Lock

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2020-08371c75fe60.json` (`TECH-6CC9A6A36DF56067`)
**Source validation:** `imported`

## When to use

- Objective 5 – Open HID Lock
- general
- SANS Holiday Hack Challenge 2020

## Steps

### 1. PROCEDURE:

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi Documented artifact: pm3 --> auto

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

### 2. PROCEDURE: (command 2)

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi Documented artifact: pm3 --> lf hid read

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

### 3. PROCEDURE: (command 3)

Now that I have the Proxmark3, I took some time reading through the help files and experimenting to understand what it does and how it works. It’s a pretty-cool RF hacking tool which allows you to read different kinds of RF cards and also to simulate them. The Proxmark3 has an auto mode which automaticlaly looks for readable cards in the vicinity and gives some info about them. It can also be set manually to look for specific kinds of RF signals. I spent some time walking around Kringlecon swipi Documented artifact: pm3--> lf hid sim –w H10301 --fc 113 --cn 6025

**Expected:** output of pm3--> wiegand list I can see that the corresponding code for a HID 26-bit is H10301.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
