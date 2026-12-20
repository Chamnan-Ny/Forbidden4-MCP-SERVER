---
id: challenge-method-based-access-control-can-be-circumvented-7a4db8
name: Method-based access control can be circumvented
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Method-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [method-based access control can be circumvented, general, unknown, method-based, access, control, can, circumvented]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-957cd7b2d2ba
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Method-based access control can be circumvented

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-957cd7b2d2ba.json` (`TECH-095235EC0F4A9F0C`)
**Source validation:** `imported`

## When to use

- Method-based access control can be circumvented
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's view the admin panel! In here, administrator can upgrade or downgrade a user. When we try to upgrade a user: It's sending a POST request to /admin-roles, and with the username and action. Now, let's log out and login as user wiener to do vertical privilege escalation! Now, what if I intercept a request, modify the location to /admin-roles? As you can see, looks like we can access /admin-roles when we're sending a GET request to /admin-roles without any parameters. How about POST

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
