---
id: challenge-geisha-1-vulnhub-walkthrough-8f3f85
name: Geisha:1: Vulnhub Walkthrough
description: > Source: https://www.hackingarticles.in/geisha1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Geisha:1: Vulnhub Walkthrough [May 19, 2020](https://www.hackingarticles.in/geisha1-vulnhub-walkthrough/) by Today, I am going to share a writeup for the boot2root challenge of the vulnhub machine “GEISHA”. It was actually an easy box based on the Linux machine and the goal is to get the root shell and then obtain flag under /root). Download it from here:**https://www.vulnhub
category: web
triggers: [geisha 1 vulnhub walkthrough, web, geisha, vulnhub, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-f9357479846a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Geisha:1: Vulnhub Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-f9357479846a.json` (`TECH-2D7A393DB57568C1`)
**Source validation:** `imported`

## When to use

- Geisha:1: Vulnhub Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/geisha1-vulnhub-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [VulnHub](https://www.hackingarticles.in/category/ctf-challenges/vulnhub/) # Geisha:1: Vulnhub Walkthrough [May 19, 2020](https://www.hackingarticles.in/geisha1-vulnhub-walkthrough/) by Today, I am going to share a writeup for the boot2root challenge of the vulnhub machine “GEISHA”. It was actually an easy box based on the Linux machine and the goal is to get the root shell and then obtain flag under /root). Download it from here:**https://www.vulnhub.com/entry/geisha-1,481/** ### **Table of Content** **Recon** * Netdiscover * Nmap **

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
