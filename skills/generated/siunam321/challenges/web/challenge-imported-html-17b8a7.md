---
id: challenge-imported-html-17b8a7
name: Imported HTML (57289b)
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic clickjacking with CSRF token protection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [imported html, csrf, unknown, imported, html]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-eaa36ef713ee
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-eaa36ef713ee.json` (`TECH-69449DBE504F9F6A`)
**Source validation:** `imported`

## When to use

- Imported HTML
- csrf
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: In here, we can update our email and delete account. View source page: Also, they're using a CSRF token try to prevent CSRF attack. Now, let's build a hidden Documented artifact: Your username is: wiener

### 2. Exploitation (command 2)

Login as user wiener: In here, we can update our email and delete account. View source page: Also, they're using a CSRF token try to prevent CSRF attack. Now, let's build a hidden Documented artifact: **Then, host it on the exploit server, and deliver to victim:** We did it! # What we've learned: 1. Basic clickjacking with CSRF token protection

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
