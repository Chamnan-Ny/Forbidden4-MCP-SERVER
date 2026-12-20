---
id: challenge-information-disclosure-on-debug-page-fc9f0c
name: Information disclosure on debug page
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [information disclosure on debug page, general, unknown, information, disclosure, debug, page]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-fb53b71de0b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Information disclosure on debug page

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-fb53b71de0b6.json` (`TECH-B1A26D541C55AB4A`)
**Source validation:** `imported`

## When to use

- Information disclosure on debug page
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's view the source page! Oh look! We found an interesting HTML comment tag! Which is an tag that pointing to PHP info page! Let's go there: In the Environment session, we found a SECRET_KEY! Documented artifact: Debug -->

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
