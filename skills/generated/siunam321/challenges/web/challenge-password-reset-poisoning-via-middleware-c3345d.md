---
id: challenge-password-reset-poisoning-via-middleware-c3345d
name: Password reset poisoning via middleware
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Password reset poisoning via middleware! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [password reset poisoning via middleware, general, unknown, password, reset, poisoning, middleware]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f725e6a70989
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Password reset poisoning via middleware

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f725e6a70989.json` (`TECH-81FA272ECFC11D89`)
**Source validation:** `imported`

## When to use

- Password reset poisoning via middleware
- general
- Unknown

## Steps

### 1. Exploitation

Login page: Let's login as user wiener: Now, let's try to reset our password in the forgot password link: Email client: Burp Suite HTTP history: When we clicked the submit button, it'll send a POST request to /forgot-password and a token, with parameter temp-forgot-password-token, new-password-1, and new-password-2. Let's try to add a HTTP header called X-Forwarded-Host. If the application accepts that HTTP header, we can know that the the reset email is generated dynamically. It worked! Armed w

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
