---
id: challenge-basic-password-reset-poisoning-c19439
name: Basic password reset poisoning
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic password reset poisoning! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [basic password reset poisoning, general, unknown, basic, password, reset, poisoning]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c5be5cd478e5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Basic password reset poisoning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c5be5cd478e5.json` (`TECH-CDB0487E3BF5D7EB`)
**Source validation:** `imported`

## When to use

- Basic password reset poisoning
- general
- Unknown

## Steps

### 1. Exploitation

Login page: In here, there is a Forgot password? link. Now, what if I intercept the change password request, and modify Host HTTP header to a domain that's under my control? To do that, I'll use the exploit server: Then, enter username carlos, and intercept the request in Burp Suite: Modify the Host header to the exploit server domain: Forward the modified request: Check exploit server's access log: Boom! We got his temp-forgot-password-token! Let's visit the real password reset URL: We can chan

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
