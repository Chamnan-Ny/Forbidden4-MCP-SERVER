---
id: challenge-server-side-template-injection-with-information-disclosure-via-user-supplied-objects-1f3e04
name: Server-side template injection with information disclosure via user-supplied objects
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection with information disclosure via user-supplied objects! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [server-side template injection with information disclosure v, general, unknown, server-side, template, injection, information, disclosure, user-supplied, objects]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-268f9e11ce33
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Server-side template injection with information disclosure via user-supplied objects

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-268f9e11ce33.json` (`TECH-53D8885BC9F5DD9E`)
**Source validation:** `imported`

## When to use

- Server-side template injection with information disclosure via user-supplied objects
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user content-manager: In previous lab, we found that we can edit product posts' template: Let's clean that up: Hmm... Looks like we can't do that. However, we know that the template engine is Django, which is written in Python. Now, many template engines expose a "self" or "environment" object of some kind, which acts like a namespace containing all objects, methods, and attributes that are supported by the template engine. In some Python based template engine, we can use the

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
