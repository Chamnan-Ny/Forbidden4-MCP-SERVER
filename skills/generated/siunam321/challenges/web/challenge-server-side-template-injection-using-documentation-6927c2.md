---
id: challenge-server-side-template-injection-using-documentation-6927c2
name: Server-side template injection using documentation
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Server-side template injection using documentation! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [server-side template injection using documentation, command_injection, unknown, server-side, template, injection, documentation]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-93a790007ac6
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Server-side template injection using documentation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-93a790007ac6.json` (`TECH-F5469568F90426A2`)
**Source validation:** `imported`

## When to use

- Server-side template injection using documentation
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user content-manager: First, we need to detect is there any Server-Side Template Injection(SSTI) vulnerability in this web application. After poking around this site, I found that we can edit product posts: As you can see, it allows us to edit product posts' template! Let's clean that up and figure out which template engine is using: Let's trigger an error: As you can see, this web application is using FreeMarker template engine, which is written in Java. Let's find out how t

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
