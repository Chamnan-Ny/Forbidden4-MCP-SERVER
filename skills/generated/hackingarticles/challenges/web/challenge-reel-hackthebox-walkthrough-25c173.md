---
id: challenge-reel-hackthebox-walkthrough-25c173
name: Reel HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/reel-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Reel HackTheBox Walkthrough [May 9, 2024](https://www.hackingarticles.in/reel-hackthebox-walkthrough/) by We consider **Reel** a Windows Active Directory machine and a hard box on **HTB**. This Reel **HackTheBox** Walkthrough showcases its uniqueness, featuring a phishing scenario that we rarely find in other machines. We start by enumerating the FTP service and find so
category: web
triggers: [reel hackthebox walkthrough, web, reel, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-1d43ff673ec3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Reel HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-1d43ff673ec3.json` (`TECH-8AD30BC75326CAD1`)
**Source validation:** `imported`

## When to use

- Reel HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/reel-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Reel HackTheBox Walkthrough [May 9, 2024](https://www.hackingarticles.in/reel-hackthebox-walkthrough/) by We consider **Reel** a Windows Active Directory machine and a hard box on **HTB**. This Reel **HackTheBox** Walkthrough showcases its uniqueness, featuring a phishing scenario that we rarely find in other machines. We start by enumerating the FTP service and find some files that reveal a user’s email address. Then, we send a phishing email with an attachment

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
