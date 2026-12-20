---
id: challenge-love-hackthebox-walkthrough-4edda4
name: Love HacktheBox Walkthrough
description: > Source: https://www.hackingarticles.in/love-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Love HacktheBox Walkthrough [September 29, 2021](https://www.hackingarticles.in/love-hackthebox-walkthrough/) by Love is a CTF hosted on Hack the Box with Beginner categories. The objective for the participant is to identify the files user.txt and root.txt on the victim’s system. ### Penetration Methodlogies **1 st Method** **Recon** * Nmap * Enumeration * Dirb **Exploi
category: web
triggers: [love hackthebox walkthrough, web, love, hackthebox, walkthrough]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-96dd2b8163ef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Love HacktheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-96dd2b8163ef.json` (`TECH-C9403221A906E745`)
**Source validation:** `imported`

## When to use

- Love HacktheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/love-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Love HacktheBox Walkthrough [September 29, 2021](https://www.hackingarticles.in/love-hackthebox-walkthrough/) by Love is a CTF hosted on Hack the Box with Beginner categories. The objective for the participant is to identify the files user.txt and root.txt on the victim’s system. ### Penetration Methodlogies **1 st Method** **Recon** * Nmap * Enumeration * Dirb **Exploit** * SSRF * Unrestricted file upload to RCE * Reverse Shell via Metasploit

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
