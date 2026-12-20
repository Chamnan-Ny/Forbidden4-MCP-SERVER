---
id: challenge-user-role-controlled-by-request-parameter-03bbcd
name: User role controlled by request parameter
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role controlled by request parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [user role controlled by request parameter, general, unknown, user, role, controlled, request, parameter]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-04903efcc899
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# User role controlled by request parameter

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-04903efcc899.json` (`TECH-1EA16D8B33E787BE`)
**Source validation:** `imported`

## When to use

- User role controlled by request parameter
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the lab background, it said: This lab has an admin panel at /admin, which identifies administrators using a forgeable cookie. Let's view our cookies! As you can see, there is a cookie called Admin, and it's value is false. Hmm... What if I change the value to true?? Will I become an administrator?? Now let's go to the admin panel at /admin: I'm allowed to go to the admin panel! Let's delete user carlos!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
