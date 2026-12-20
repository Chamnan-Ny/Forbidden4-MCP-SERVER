---
id: challenge-domdom-1-vulnhub-walkthrough-94c751
name: DomDom: 1 Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/domdom-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # DomDom: 1 Vulnhub Walkthrough [July 27, 2019](https://www.hackingarticles.in/domdom-1-vulnhub-walkthrough/) by DomDom is another CTF challenge based on PHP mis-functionality and credit goes to Avraham Cohen for designing this VM. Here you need to identify bug to get reverse shell connection of the machine and try to access root shell. This VM can be downloaded from given bel
category: web
triggers: [domdom 1 vulnhub walkthrough, web, domdom, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-97f7f43e9f03
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DomDom: 1 Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-97f7f43e9f03.json` (`TECH-F552D5CA4EFC5160`)
**Source validation:** `imported`

## When to use

- DomDom: 1 Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/domdom-1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # DomDom: 1 Vulnhub Walkthrough [July 27, 2019](https://www.hackingarticles.in/domdom-1-vulnhub-walkthrough/) by DomDom is another CTF challenge based on PHP mis-functionality and credit goes to Avraham Cohen for designing this VM. Here you need to identify bug to get reverse shell connection of the machine and try to access root shell. This VM can be downloaded from given below link and its level is set to easy for beginners. Download Link: https://www.vulnhub.com/ent

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
