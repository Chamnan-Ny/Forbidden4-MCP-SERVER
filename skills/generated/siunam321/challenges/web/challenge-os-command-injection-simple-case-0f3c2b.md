---
id: challenge-os-command-injection-simple-case-0f3c2b
name: OS command injection, simple case
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: OS command injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [os command injection simple case, command_injection, unknown, command, injection, simple, case]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-77e100a244c4
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OS command injection, simple case

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-77e100a244c4.json` (`TECH-725B50384FDE236F`)
**Source validation:** `imported`

## When to use

- OS command injection, simple case
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Product stock checker: Let's click the Check stock button, and intercept the request via Burp Suite: When we clicked that button, it'll send a POST request to /product/stock, with parameter productId=1 and storeId=1. Let's test for command injection: As you can see, when we provide single quote, it triggers an sh shell error! Which indicates that the storeId parameter is vulnerable to OS command injection! Let's execute whoami command via &&, which tells the sh shell also run this com

```bash
&& whoami
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
