---
id: challenge-challenges-627081
name: CHALLENGES
description: Challenge 1 - Mongo Pilfer Challenge Challenge 2 - Escape Ed Challenge 3 - Nyanshell Challenge 4 - Frosty Keypad Challenge 5 - Graylog Challege 6 - IOT Braces Challenge 7 - Linux Path Challenge 8 - Xmas Cheer Laser Challenge 9 - Holiday Hack Trail
category: misc
triggers: [challenges, general, sans holiday hack challenge 2019]
tools: [file, john]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2019-251d16278b29
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CHALLENGES

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2019-251d16278b29.json` (`TECH-B42C2D6A38690518`)
**Source validation:** `imported`

## When to use

- CHALLENGES
- general
- SANS Holiday Hack Challenge 2019

## Steps

### 1. PROCEDURE:

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’ Documented artifact: > Get-Content /home/callingcard.txt

**Expected:** output more readable.

### 2. PROCEDURE: (command 2)

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’ Documented artifact: > Get-History

**Expected:** output more readable.

### 3. PROCEDURE: (command 3)

This one was particularly challenging for me as it uses Windows Powershell commands. I have absolutely no experience with Powershell so I had to do tons of Googling for every command I wanted to run. This gives a hint to check command history, so… It is also worth noting the entry: angle?val=65.5 - is this the angle to use? Running Get-History | Format-List –Property * makes the output more readable. This is particularly interesting: Let’s have a look at the environment variables: Looks like we’ Documented artifact: > Get-ChildItem Env: | Format-List

**Expected:** output more readable.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
