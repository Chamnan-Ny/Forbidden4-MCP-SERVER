---
id: challenge-intelligence-hackthebox-walkthrough-c53a9b
name: Intelligence HacktheBox Walkthrough
description: > Source: https://www.hackingarticles.in/intelligence-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Intelligence HacktheBox Walkthrough [January 23, 2022](https://www.hackingarticles.in/intelligence-hackthebox-walkthrough/) by HackTheBox rates Intelligence as a CTF Windows box with a difficulty of “medium”. The machine covers OSINT, AD attacks, and silver ticket for privilege escalation. ### Table of Content **Network Scanning** * Nmap **Enumeration** * Direct
category: web
triggers: [intelligence hackthebox walkthrough, web, intelligence, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-2603540524c3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intelligence HacktheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-2603540524c3.json` (`TECH-325EA781A0552D55`)
**Source validation:** `imported`

## When to use

- Intelligence HacktheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/intelligence-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Intelligence HacktheBox Walkthrough [January 23, 2022](https://www.hackingarticles.in/intelligence-hackthebox-walkthrough/) by HackTheBox rates Intelligence as a CTF Windows box with a difficulty of “medium”. The machine covers OSINT, AD attacks, and silver ticket for privilege escalation. ### Table of Content **Network Scanning** * Nmap **Enumeration** * Directory enumeration to find PDFs * Extracting usernames from PDF’s exif * Hunting pas

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
