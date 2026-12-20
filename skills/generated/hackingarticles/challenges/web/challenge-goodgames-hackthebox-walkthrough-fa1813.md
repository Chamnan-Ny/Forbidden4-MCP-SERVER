---
id: challenge-goodgames-hackthebox-walkthrough-fa1813
name: GoodGames HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/goodgames-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # GoodGames HackTheBox Walkthrough [December 20, 2022](https://www.hackingarticles.in/goodgames-hackthebox-walkthrough/) by GoodGames is a Linux machine and is considered an easy box. but it was tricky indeed. On this box, we will begin with a basic port scan and move laterally. Then we will enumerate domain name and subdomains. Then we will exploit SQL Injection vul
category: web
triggers: [goodgames hackthebox walkthrough, web, goodgames, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-f26a99f78a77
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# GoodGames HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-f26a99f78a77.json` (`TECH-D3F7D6527D597330`)
**Source validation:** `imported`

## When to use

- GoodGames HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/goodgames-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # GoodGames HackTheBox Walkthrough [December 20, 2022](https://www.hackingarticles.in/goodgames-hackthebox-walkthrough/) by GoodGames is a Linux machine and is considered an easy box. but it was tricky indeed. On this box, we will begin with a basic port scan and move laterally. Then we will enumerate domain name and subdomains. Then we will exploit SQL Injection vulnerability using burp and SQLmap. Exploitation of the server-side template injection (SSTI) wil

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
