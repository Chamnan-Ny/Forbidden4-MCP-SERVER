---
id: challenge-banjo-68e209
name: Banjo
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy
category: misc
triggers: [banjo, scripting, nahamcon eu ctf 2022]
tools: [strings, file]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-7962226d65b9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Banjo

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7962226d65b9.json` (`TECH-6E78B50854D73FF5`)
**Source validation:** `imported`

## When to use

- Banjo
- scripting
- NahamCon EU CTF 2022

## Steps

### 1. Background

Author: @JohnHammond#6971 Oooh, that classic twang! The banjo is one of my favorite strings) instruments! Download the file below. Attachments:

**Expected:** ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Banjo] └─# file banjo.jpg banjo.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 366x400, components 3

### 2. Find The Flag

As the challenge's background suggested, we need to use Linux command strings! Note: In here, I used strings command, then I piped (|) it, or I let the output of the strings command to the next command, which is grep. And grep -o flag is to find only match result, then -E flag is to use regular expression(regex) to find the flag. Found it! Flag: <REDACTED_FLAG> Documented artifact: ┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Banjo] └─# strings banjo.jpg | grep -oE '<REDACTED_FLAG>' <REDACTED_FLAG>

**Expected:** output of the strings command to the next command, which is grep.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
