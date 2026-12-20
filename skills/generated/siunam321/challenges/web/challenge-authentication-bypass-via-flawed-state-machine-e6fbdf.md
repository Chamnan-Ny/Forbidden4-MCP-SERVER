---
id: challenge-authentication-bypass-via-flawed-state-machine-e6fbdf
name: Authentication bypass via flawed state machine
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via flawed state machine! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [authentication bypass via flawed state machine, authentication_bypass, unknown, authentication, bypass, flawed, state, machine]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-61c97d037824
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Authentication bypass via flawed state machine

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-61c97d037824.json` (`TECH-727E732603B778A5`)
**Source validation:** `imported`

## When to use

- Authentication bypass via flawed state machine
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In here, we can choose a role: User or Content author. Let's select User and intercept the request via Burp Suite: When we clicked the Select button, it'll send a POST request to /role-selector, with parameter role and csrf. Let's forward that request and click the My account link: Now, what if we select Content author role? It seems like no difference between those roles. Let's try to reach to the admin panel /admin: It's only available to administrator. Now, le

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
