---
id: challenge-2fa-simple-bypass-87c12d
name: 2FA simple bypass
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: 2FA simple bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [2fa simple bypass, general, unknown, simple, bypass]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-faa84522f889
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 2FA simple bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-faa84522f889.json` (`TECH-04952C834F90BA90`)
**Source validation:** `imported`

## When to use

- 2FA simple bypass
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In here, we're prompted to another login page, which requires a 4 digits security code. Email client: Enter 4 digits security code: Now let's login as user carlos and bypass the 2FA: In here, since we're already logged in via a valid username and password, we're technically logged in! Why not just go to /my-account page? Nice! The application doesn't check we have entered a valid 2FA code or not!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
