---
id: challenge-hackthebox-wall-walkthrough-679c6a
name: HacktheBox Wall Walkthrough
description: > Source: https://www.hackingarticles.in/hack-the-box-wall-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # HacktheBox Wall Walkthrough [March 26, 2020](https://www.hackingarticles.in/hack-the-box-wall-walkthrough/) by Today we are going to crack a machine called Wall. It was created by aksar. This is a Capture the Flag type of challenge. This machine is hosted on HackTheBox. Let’s get cracking!! ### Penetration Testing Methodology * **Network Scanning** * Nmap * **Enumerat
category: web
triggers: [hackthebox wall walkthrough, web, hackthebox, wall, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-4d1b36e8b2c9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# HacktheBox Wall Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-4d1b36e8b2c9.json` (`TECH-7DC226912187A033`)
**Source validation:** `imported`

## When to use

- HacktheBox Wall Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/hack-the-box-wall-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # HacktheBox Wall Walkthrough [March 26, 2020](https://www.hackingarticles.in/hack-the-box-wall-walkthrough/) by Today we are going to crack a machine called Wall. It was created by aksar. This is a Capture the Flag type of challenge. This machine is hosted on HackTheBox. Let’s get cracking!! ### Penetration Testing Methodology * **Network Scanning** * Nmap * **Enumeration** * Browsing HTTP Service at port 80 * Directory Bruteforce using DirBust

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
