---
id: challenge-paper-hackthebox-walkthrough-3d186b
name: Paper HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/paper-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Paper HackTheBox Walkthrough [December 19, 2022](https://www.hackingarticles.in/paper-hackthebox-walkthrough/) by Paper is regarded as a simple box, or hackthebox, that runs Linux. We’ll start with a simple port scan on this box and proceed laterally. Next, in order to find the secret chat domain, we will list all of the domain names and take use of a weakness in the W
category: web
triggers: [paper hackthebox walkthrough, web, paper, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-bb4ee47d2502
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Paper HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-bb4ee47d2502.json` (`TECH-DEF35AD81A027F96`)
**Source validation:** `imported`

## When to use

- Paper HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/paper-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Paper HackTheBox Walkthrough [December 19, 2022](https://www.hackingarticles.in/paper-hackthebox-walkthrough/) by Paper is regarded as a simple box, or hackthebox, that runs Linux. We’ll start with a simple port scan on this box and proceed laterally. Next, in order to find the secret chat domain, we will list all of the domain names and take use of a weakness in the WordPress plugin that allows secrets to leak. Then, in order to gain the first foothold on the t

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
