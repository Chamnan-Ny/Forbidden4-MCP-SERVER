---
id: challenge-tre-1-vulnhub-walkthrough-526c0c
name: Tre:1 Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/tre1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Tre:1 Vulnhub Walkthrough [July 4, 2020](https://www.hackingarticles.in/tre1-vulnhub-walkthrough/) by Today, I am going to share a writeup for the boot2root challenge of the vulnhub machine “Tre:1”. It is made by SunCSR team difficulty level of this machine is the intermediate level. And for this machine goal is to read the root shell. Download it from here: **https://www.vulnhu
category: web
triggers: [tre 1 vulnhub walkthrough, web, tre, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-83793bb540ca
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Tre:1 Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-83793bb540ca.json` (`TECH-94CC4A3005AE3CDC`)
**Source validation:** `imported`

## When to use

- Tre:1 Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/tre1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Tre:1 Vulnhub Walkthrough [July 4, 2020](https://www.hackingarticles.in/tre1-vulnhub-walkthrough/) by Today, I am going to share a writeup for the boot2root challenge of the vulnhub machine “Tre:1”. It is made by SunCSR team difficulty level of this machine is the intermediate level. And for this machine goal is to read the root shell. Download it from here: **https://www.vulnhub.com/entry/tre-1,483/** ### **Table of Content** **Recon** * Netdiscover * Nmap * di

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
