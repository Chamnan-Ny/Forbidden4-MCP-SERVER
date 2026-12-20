---
id: challenge-referer-based-access-control-4e49ce
name: Referer-based access control
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Referer-based access control! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [referer-based access control, general, unknown, referer-based, access, control]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1036fbff6a7e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Referer-based access control

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1036fbff6a7e.json` (`TECH-0751E39458F01087`)
**Source validation:** `imported`

## When to use

- Referer-based access control
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's login as administrator to view the admin panel: In here, we can see an adminstrator level user can upgrade or downgrade a user's privilege. Let's try to upgrade a user privilege, and intercept that request via Burp Suite: When an administrator try to upgrade a user, it'll send a GET request to /admin-roles, with the parameter: username and action (upgrade/downgrade). Also, it includes a Referer HTTP header! Armed with above information, we can login as user wiener, and try to es

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
