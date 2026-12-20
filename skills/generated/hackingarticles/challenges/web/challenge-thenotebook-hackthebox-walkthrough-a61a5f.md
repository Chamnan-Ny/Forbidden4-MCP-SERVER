---
id: challenge-thenotebook-hackthebox-walkthrough-a61a5f
name: TheNotebook HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/thenotebook-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # TheNotebook HackTheBox Walkthrough [October 16, 2021](https://www.hackingarticles.in/thenotebook-hackthebox-walkthrough/) by We’ll look at another one of HackTheBox machines today, called “TheNotebook.” It is a medium difficulty box targeting the commonly found threat of using insecure JWT token implementation. A user is able to gain access to the system by forgi
category: web
triggers: [thenotebook hackthebox walkthrough, web, thenotebook, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-6ae638734a35
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TheNotebook HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-6ae638734a35.json` (`TECH-71F76BE7B1E8F373`)
**Source validation:** `imported`

## When to use

- TheNotebook HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/thenotebook-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # TheNotebook HackTheBox Walkthrough [October 16, 2021](https://www.hackingarticles.in/thenotebook-hackthebox-walkthrough/) by We’ll look at another one of HackTheBox machines today, called “TheNotebook.” It is a medium difficulty box targeting the commonly found threat of using insecure JWT token implementation. A user is able to gain access to the system by forging this token and adding desired values. We’d own the root user by targeting it. Here is the me

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
