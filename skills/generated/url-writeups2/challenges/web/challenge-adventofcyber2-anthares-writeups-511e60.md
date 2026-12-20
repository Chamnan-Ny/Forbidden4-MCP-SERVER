---
id: challenge-adventofcyber2-anthares-writeups-511e60
name: AdventOfCyber2 - Anthares WriteUps
description: > Source: https://anthares101.com/TryHackMe%21/AdventOfCyber2/ # AdventOfCyber2
category: web
triggers: [adventofcyber2 - anthares writeups, web, adventofcyber2, anthares, writeups]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-041a9ee3c908
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AdventOfCyber2 - Anthares WriteUps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-041a9ee3c908.json` (`TECH-6508FBA9357B68C9`)
**Source validation:** `imported`

## When to use

- AdventOfCyber2 - Anthares WriteUps
- web

## Steps

### 1. Task 29

### NMAP scan Starting Nmap 7.91 ( https://nmap.org ) at 2020-12-24 12:16 EST Nmap scan report for 10.10.110.96 Host is up (0.049s latency). Not shown: 998 closed ports PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.29 ((Ubuntu)) |_http-server-header: Apache/2.4.29 (Ubuntu) 65000/tcp open http Apache httpd 2.4.29 ((Ubuntu)) | http-cookie-flags: | /: | PHPSESSID: |_ httponly flag not set |_http-server-header: Apache/2.4.29 (Ubuntu) |_http-title: Light Cycle Service detection performed. Please report any incorrect results at https://nmap.org/submit/ . Nmap done: 1 IP address (1 host up) scanned in 21.94 seconds ### Gobuster scan ===================================================

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
