---
id: challenge-user-id-controlled-by-request-parameter-with-data-leakage-in-redirect-419054
name: User ID controlled by request parameter with data leakage in redirect
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with data leakage in redirect! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [user id controlled by request parameter with data leakage in, general, unknown, user, controlled, request, parameter, data, leakage, redirect]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-24d41d632920
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User ID controlled by request parameter with data leakage in redirect

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-24d41d632920.json` (`TECH-C4DBBA97A7D8B312`)
**Source validation:** `imported`

## When to use

- User ID controlled by request parameter with data leakage in redirect
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the previous labs, we found that the My account link is supplying an id GET parameter: What if I change the id value to user carlos? Hmm... It's redirecting me to /login... How about I do that in Burp Suite Repeater?? Oh!! We found user carlos API key!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
