---
id: challenge-blind-os-command-injection-with-time-delays-610e66
name: Blind OS command injection with time delays
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with time delays! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [blind os command injection with time delays, command_injection, unknown, blind, command, injection, time, delays]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b343dd2b59f8
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blind OS command injection with time delays

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b343dd2b59f8.json` (`TECH-13F919A25BEF2BEC`)
**Source validation:** `imported`

## When to use

- Blind OS command injection with time delays
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Feedback page: Let's try to submit a feedback, and intercept the request via Burp Suite: When we clicked the Submit feedback button, it'll send a POST request to /feedback/submit, with parameter csrf, name, email, subject, and message. Let's test for OS command injection! The email, subject and message parameters seems interesting, it might be parsed to a shell command call mail. If in that case, we can try to injection a payload: In here, we pipe(parse) the previous command into ping

```bash
|| ping -c 10 127.0.0.1%0a
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
