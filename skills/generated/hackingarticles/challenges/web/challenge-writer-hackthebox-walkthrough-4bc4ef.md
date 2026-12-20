---
id: challenge-writer-hackthebox-walkthrough-4bc4ef
name: Writer HackTheBox Walkthrough
description: > Source: https://www.hackingarticles.in/writer-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Writer HackTheBox Walkthrough [January 19, 2022](https://www.hackingarticles.in/writer-hackthebox-walkthrough/) by Writer is a CTF Linux box with difficulty rated as “medium” on the HackTheBox platform. The machine covers SQL injection vulnerability and privilege escalation using SMTP. ### Table of Content **Network Scanning** * Nmap **Enumeration** * Directory enumer
category: web
triggers: [writer hackthebox walkthrough, web, writer, hackthebox, walkthrough]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: hackingarticles-2026-12-03-b8ca93cde515
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Writer HackTheBox Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `hackingarticles-2026-12-03-b8ca93cde515.json` (`TECH-BDAD0A6A55434937`)
**Source validation:** `imported`

## When to use

- Writer HackTheBox Walkthrough
- web

## Steps

### 1. Reproduce the walkthrough

> Source: https://www.hackingarticles.in/writer-hackthebox-walkthrough/ [CTF Challenges](https://www.hackingarticles.in/category/ctf-challenges/), [HackTheBox](https://www.hackingarticles.in/category/ctf-challenges/hackthebox/) # Writer HackTheBox Walkthrough [January 19, 2022](https://www.hackingarticles.in/writer-hackthebox-walkthrough/) by Writer is a CTF Linux box with difficulty rated as “medium” on the HackTheBox platform. The machine covers SQL injection vulnerability and privilege escalation using SMTP. ### Table of Content **Network Scanning** * Nmap **Enumeration** * Directory enumeration to find admin page * Detecting SQL injection on the login page **Exploitati

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
