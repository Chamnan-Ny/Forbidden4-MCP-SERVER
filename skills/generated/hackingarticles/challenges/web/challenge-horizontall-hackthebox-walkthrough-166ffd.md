---
id: challenge-horizontall-hackthebox-walkthrough-166ffd
name: Horizontall HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/horizontall-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Horizontall HackTheBox Walkthrough [February 15, 2022](https://www.hackingarticles.in/horizontall-hackthebox-walkthrough/) by Horizontall is an “easy” rated CTF Linux box on Hack The Box platform. The box covers initial compromise by exploiting Strapi RCE vulnerability and escalating privileges by tunnelling an internal application (Laravel) to a local machine an
category: web
triggers: [horizontall hackthebox walkthrough, web, horizontall, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-5d5ed505c736
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Horizontall HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-5d5ed505c736.json` (`TECH-296EA4422C583E8E`)
**Source validation:** `imported`

## When to use

- Horizontall HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/horizontall-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Horizontall HackTheBox Walkthrough [February 15, 2022](https://www.hackingarticles.in/horizontall-hackthebox-walkthrough/) by Horizontall is an “easy” rated CTF Linux box on Hack The Box platform. The box covers initial compromise by exploiting Strapi RCE vulnerability and escalating privileges by tunnelling an internal application (Laravel) to a local machine and running a PoC exploit on Laravel v 7.4.18 ### Table of Content **Network Scanning** * nm

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
