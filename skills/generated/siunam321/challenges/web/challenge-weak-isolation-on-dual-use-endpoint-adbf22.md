---
id: challenge-weak-isolation-on-dual-use-endpoint-adbf22
name: Weak isolation on dual-use endpoint
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Weak isolation on dual-use endpoint! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [weak isolation on dual-use endpoint, csrf, unknown, weak, isolation, dual-use, endpoint]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a2d7cfd2d104
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Weak isolation on dual-use endpoint

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a2d7cfd2d104.json` (`TECH-3319DBDAD8B68110`)
**Source validation:** `imported`

## When to use

- Weak isolation on dual-use endpoint
- csrf
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In here, we can see that we can change our account's password! Let's try to change our password and intercept the request via Burp Suite: When we clicked the Change password button, it'll send a POST request to /my-account/change-password, with parameter csrf, username, current-password, new-password-1, and new-password-2. Hmm... What if parameter current-password or new-password-1 or new-password-2 value is missing? New passwords do not match. We also see that t

**Expected:** we see the username is administrator, however, the parameter current-password is incorrect.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
