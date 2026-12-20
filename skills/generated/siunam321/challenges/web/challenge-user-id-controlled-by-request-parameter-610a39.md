---
id: challenge-user-id-controlled-by-request-parameter-610a39
name: User ID controlled by request parameter
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [user id controlled by request parameter, general, unknown, user, controlled, request, parameter]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8934499966e6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User ID controlled by request parameter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8934499966e6.json` (`TECH-F22F892F8A3ED726`)
**Source validation:** `imported`

## When to use

- User ID controlled by request parameter
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: Let's view the source! In here, we can see the /my-account page can supply an id GET parameter! What if I change it to another users? Like user carlos: Boom! I'm user carlos, and found his API key!

**Expected:** [...] Home| My account| Log out| [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
