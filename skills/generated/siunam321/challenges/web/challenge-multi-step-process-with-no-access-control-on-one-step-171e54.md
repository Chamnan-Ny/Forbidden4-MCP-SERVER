---
id: challenge-multi-step-process-with-no-access-control-on-one-step-171e54
name: Multi-step process with no access control on one step
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multi-step process with no access control on one step! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [multi-step process with no access control on one step, general, unknown, multi-step, process, access, control, one, step]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a504fac1229a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Multi-step process with no access control on one step

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a504fac1229a.json` (`TECH-435DBFEC58DE1BFB`)
**Source validation:** `imported`

## When to use

- Multi-step process with no access control on one step
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's login as administrator to view the admin panel! In here, administrator can upgrade or downgrade a user's privilege. Let's try to upgrade and downgrade a user's privilege, and intercept the request via Burp Suite: When administrator try to upgrade a user, it'll send a POST request to /admin-roles, with parameter: username and action (upgrade/downgrade). After sending a POST request, a confirm page will be prompt: If we click Yes, it'll send a POST request again: However, this tim

**Expected:** we see 1 more parameter: confirmed is set to true.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
