---
id: challenge-catscii-b7972b
name: catscii
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy
category: misc
triggers: [catscii, general, nahamcon eu ctf 2022]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-ebdb0ecb94a1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# catscii

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ebdb0ecb94a1.json` (`TECH-A348204E395CEAA2`)
**Source validation:** `imported`

## When to use

- catscii
- general
- NahamCon EU CTF 2022

## Steps

### 1. Background

Author: @JohnHammond#6971 Do you know what the cat) command does in the Linux command-line? Download the files below. Attachments:

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/catscii] └─# file catscii catscii: ASCII text

### 2. Find The Flag

In the challenge's background and the title, it's clear that we need to use Linux command cat to concatenate(read) the flag! Found it! Flag: <REDACTED_FLAG> Documented artifact: ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/catscii] └─# cat catscii ,_ _ |\\_,-~/ / _ _ | ,--. ( @ @ ) / ,-' \ _T_/-._( ( Your `cat` found a flag! / `. \ This is what the standard flag format looks like... | _ \ | Submit these on the scoreboard for points! \ \ , / | || |-_\__ / ((_/`(____,-' <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
