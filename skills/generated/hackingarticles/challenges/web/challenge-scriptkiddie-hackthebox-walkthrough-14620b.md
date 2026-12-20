---
id: challenge-scriptkiddie-hackthebox-walkthrough-14620b
name: Scriptkiddie HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/scriptkiddie-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Scriptkiddie HackTheBox Walkthrough [September 23, 2021](https://www.hackingarticles.in/scriptkiddie-hackthebox-walkthrough/) by Script Kiddie is a CTF hosted on Hack the Box with Beginner categories. The objective for the participant is to identify the files user.txt and root.txt on the victim’s system. ### **Penetration Methodlogies ** **Recon** * Nmap * Enume
category: web
triggers: [scriptkiddie hackthebox walkthrough, web, scriptkiddie, hackthebox, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-be4fa650255e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Scriptkiddie HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-be4fa650255e.json` (`TECH-AC12631CAE6FC0C5`)
**Source validation:** `imported`

## When to use

- Scriptkiddie HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/scriptkiddie-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Scriptkiddie HackTheBox Walkthrough [September 23, 2021](https://www.hackingarticles.in/scriptkiddie-hackthebox-walkthrough/) by Script Kiddie is a CTF hosted on Hack the Box with Beginner categories. The objective for the participant is to identify the files user.txt and root.txt on the victim’s system. ### **Penetration Methodlogies ** **Recon** * Nmap * Enumeration **Exploit** * Generating apk * Netcat Reverse Connection **Post Enumerat

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
