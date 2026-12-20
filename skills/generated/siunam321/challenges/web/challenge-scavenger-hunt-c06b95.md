---
id: challenge-scavenger-hunt-c06b95
name: Scavenger Hunt
description: Welcome to my another writeup! In this picoGym challenge, you'll learn: Inspecting HTML, viewing web crawler file (robots.txt), Apache's .htaccess file, and MacOS .DS_Store file! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [scavenger hunt, general, unknown, scavenger, hunt]
tools: [curl, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f74fe8d7cc1c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Scavenger Hunt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f74fe8d7cc1c.json` (`TECH-0793D11FB8C093BF`)
**Source validation:** `imported`

## When to use

- Scavenger Hunt
- general
- Unknown

## Steps

### 1. Enumeration

Home page: Pretty empty. Let's view the source page: We found the first 3 parts of the flag in the HTML comment! <REDACTED_FLAG>'s part 2: h4ts_4_l0 */ - Flag: <REDACTED_FLAG>'

**Expected:** [...] Scavenger Hunt [...] Here's the first part of the flag: <REDACTED_FLAG> [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
