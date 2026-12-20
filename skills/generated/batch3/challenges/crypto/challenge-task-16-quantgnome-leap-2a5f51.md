---
id: challenge-task-16-quantgnome-leap-2a5f51
name: TASK 16 - Quantgnome Leap
description: Kevin in the Retro Store needs help rewinding tech and going in reverse. Extract the flag and enter it here.
category: crypto
triggers: [task 16 - quantgnome leap, xor, sans holiday hack challenge 2025, task, quantgnome, leap]
tools: [strings, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-5bc91432f857
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 16 - Quantgnome Leap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-5bc91432f857.json` (`TECH-B3182E9C896AA2B9`)
**Source validation:** `imported`

## When to use

- TASK 16 - Quantgnome Leap
- xor
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

Kevin gives us a 5.25" floppy containg a BASIC program - oh.....this really brings back soem fond memories!! Luckily BASIC is a pretty straightforward language to understand. The program declares two variables at the start ENC_PASS$ and ENC_FLAG and these seem to both contain encrypted (or encoded) strings. The program then asks the user to enter a password and checks whether it is the same length as ENC_PASS$ - so we know that the password it is expecting is 8 characters long. Next the program Documented artifact: [ { "op": "XOR", "args": [{ "option": "Decimal", "string": "7" }, "Standard", false] } ]

**Expected:** gives us a 5.

### 2. PROCEDURE : (command 2)

Kevin gives us a 5.25" floppy containg a BASIC program - oh.....this really brings back soem fond memories!! Luckily BASIC is a pretty straightforward language to understand. The program declares two variables at the start ENC_PASS$ and ENC_FLAG and these seem to both contain encrypted (or encoded) strings. The program then asks the user to enter a password and checks whether it is the same length as ENC_PASS$ - so we know that the password it is expecting is 8 characters long. Next the program Documented artifact: 30 ENC_FLAG$ = "DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz" ' old "DSA|qnisf`bX_huXariz"

**Expected:** gives us a 5.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
