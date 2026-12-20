---
id: challenge-year-of-the-fox-6d9487
name: Year of the Fox
description: > Source: https://clayton-galy.notion.site/Year-of-the-Fox-9172b0aa08ce492fb2fea74c31142e72 Clayton Galy July 25, 2021 > Hydra Brute-Force > Remote Command Injection > Socat Port Forward > Execution Flow Hijack My other TryHackMe writeups: Starting with a port scan Nmap scan report for 10.10.12.132 Host is up (0.21s latency). Not shown: 997 closed ports PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.29 | http-auth: | HTTP/1.1 401 Unauthorized\x0D |_ Basic realm=You want in? Gotta guess the password!|_http-server-header: Apache/2.4.29 (Ubuntu)|_http-title: 401 Unauthorized 139/tcp
category: web
triggers: [year of the fox, web, year, fox]
tools: [nmap, hydra, nc, smbclient, enum4linux, socat]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-ff4b1eeda5df
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [crackmapexec]
---
# Year of the Fox

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-ff4b1eeda5df.json` (`TECH-9EFE77EF411E2D23`)
**Source validation:** `imported`

## When to use

- Year of the Fox
- web

## Steps

### 1. Reproduce the writeup

> Source: https://clayton-galy.notion.site/Year-of-the-Fox-9172b0aa08ce492fb2fea74c31142e72 Clayton Galy July 25, 2021 > Hydra Brute-Force > Remote Command Injection > Socat Port Forward > Execution Flow Hijack My other TryHackMe writeups: Starting with a port scan Nmap scan report for 10.10.12.132 Host is up (0.21s latency). Not shown: 997 closed ports PORT STATE SERVICE VERSION 80/tcp open http Apache httpd 2.4.29 | http-auth: | HTTP/1.1 401 Unauthorized\x0D |_ Basic realm=You want in? Gotta guess the password!|_http-server-header: Apache/2.4.29 (Ubuntu)|_http-title: 401 Unauthorized 139/tcp open netbios-ssn Samba smbd 3.X - 4.X (workgroup: YEAROFTHEFOX)445/tcp open netbios-ssn Sa

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
