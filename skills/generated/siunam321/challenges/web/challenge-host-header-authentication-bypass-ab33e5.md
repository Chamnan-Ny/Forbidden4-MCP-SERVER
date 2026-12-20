---
id: challenge-host-header-authentication-bypass-ab33e5
name: Host header authentication bypass
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Host header authentication bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [host header authentication bypass, authentication_bypass, unknown, host, header, authentication, bypass]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8c9de2a05698
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Host header authentication bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8c9de2a05698.json` (`TECH-19AC63ABD19D95A0`)
**Source validation:** `imported`

## When to use

- Host header authentication bypass
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Home page: Let's go to the admin panel(/admin): it's only available to local users. In the lab's background, it said: This lab makes an assumption about the privilege level of the user based on the HTTP Host header. Hmm... What if I intercept the GET request to /admin, and then modify the Host header to localhost? Let's forward that request: Oh! I can access to the admin panel! Let's delete user carlos! Nice!

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
