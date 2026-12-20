---
id: challenge-inconsistent-security-controls-672b3e
name: Inconsistent security controls
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Inconsistent security controls! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [inconsistent security controls, general, unknown, inconsistent, security, controls]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-307f32c533d5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Inconsistent security controls

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-307f32c533d5.json` (`TECH-8C0A731DA7BE9877`)
**Source validation:** `imported`

## When to use

- Inconsistent security controls
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's register an account: In here, we can see that the DontWannaCry company is using dontwannacry.com as the email domain. Also, we can go to Email client to get a new email address: Our email: attacker@exploit-0ae0001703bbf4a6c0e86cfd01cb0052.exploit-server.net Now we can register an account: Let's login as user attacker: In here, we can try to go to the admin panel at /admin: Hmm... It's only available to DontWannaCry user. Now, what if I change to email address to attacker@dontwan

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
