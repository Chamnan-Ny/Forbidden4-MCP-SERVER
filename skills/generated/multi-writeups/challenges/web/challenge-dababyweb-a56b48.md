---
id: challenge-dababyweb-a56b48
name: DababyWeb
description: Dababy wanted to share a message, but he seemed to put it too high up...
category: web
triggers: [dababyweb, general, ritsec 2021]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-978a562b97a1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DababyWeb

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-978a562b97a1.json` (`TECH-2C2AA2430F972809`)
**Source validation:** `imported`

## When to use

- DababyWeb
- general
- Ritsec 2021

## Steps

### 1. Solution

Visiting the page gives us a website dedicated to dababy and it has 2 links. The first link takes you to a wweb page which takes your input and gives it back in the website and the second link is just a webpage with some text. In first link, If you try to execute some shell commands with functions such as exec, shell_exec and system we get nothing back but there is another way to execute commands in php and that is double backtics. We can execute shell commands as *\ls\*, this gives only a singl

**Expected:** gives us a website dedicated to dababy and it has 2 links.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
