---
id: challenge-welcome-to-filterland-4d25d2
name: Welcome to Filterland
description: Before opening the site, I usually use my tool to scrape for comments and other stuff: Here is the website: I obviously don't know the password, so time to look at the source code.
category: web
triggers: [welcome to filterland, general, unknown, welcome, filterland]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-neton-writeups-2021-f61627a50c2c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Welcome to Filterland

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-f61627a50c2c.json` (`TECH-5BC7398E25D8DCAB`)
**Source validation:** `imported`

## When to use

- Welcome to Filterland
- general
- Unknown

## Steps

### 1. Web enumeration

Before opening the site, I usually use my tool to scrape for comments and other stuff: Here is the website: I obviously don't know the password, so time to look at the source code.

**Expected:** webctf http://{target_ip}:8000/ ============= COMMENTS ============= [+] 1 : I have made the file check.php.bak available to you. Please, send me an email if you find something wrong ============= SCRIPTS ============= ============= IMAGES ============= sources: -------- alts: ----- =================== INTERESTING HEADERS =================== Server : Apache/2.4.38 (Debian)

### 2. check.php

What? After substitution it checks our password? That's right! That is the filter. So how can we do this? Well... Google!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
