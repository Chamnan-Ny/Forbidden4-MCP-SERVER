---
id: challenge-tryhackme-crocc-crew-chris-meistre-penetration-tester-aspiring-red-teamer-oscp-osep-oswe-osed-osce3-pnpt-0f0d8c
name: TryHackMe - Crocc Crew – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | OSWE | OSED | OSCE3 | PNPT
description: > Source: https://chrismeistre.github.io/TryHackMe-Crocc-Crew/ # TryHackMe - Crocc Crew This is another one of those challenges I could test my Active Directory skills that I honed during OSEP. It was a tough challenge, and what made it tougher was the unusual way you get to the initial creds. The room is called Crocc Crew, and is available at <https://tryhackme.com/room/crocccrew>. ### Portscan The first thing I did was a portscan: PORT STATE SERVICE VERSION 53/tcp open domain Simple DNS Plus 80/tcp open http Microsoft IIS httpd 10.0 |_http-csrf: Couldn't find any CSRF vulnerabilities. |_http
category: web
triggers: [tryhackme - crocc crew chris meistre penetration tester aspi, web, tryhackme, crocc, crew, chris, meistre, penetration, tester, aspiring]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups3-2026-12-03-77d00c82a19f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe - Crocc Crew – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | OSWE | OSED | OSCE3 | PNPT

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups3-2026-12-03-77d00c82a19f.json` (`TECH-9BB91F80650DB8B1`)
**Source validation:** `imported`

## When to use

- TryHackMe - Crocc Crew – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | OS
- web

## Steps

### 1. Reproduce the writeup

> Source: https://chrismeistre.github.io/TryHackMe-Crocc-Crew/ # TryHackMe - Crocc Crew This is another one of those challenges I could test my Active Directory skills that I honed during OSEP. It was a tough challenge, and what made it tougher was the unusual way you get to the initial creds. The room is called Crocc Crew, and is available at <https://tryhackme.com/room/crocccrew>. ### Portscan The first thing I did was a portscan: PORT STATE SERVICE VERSION 53/tcp open domain Simple DNS Plus 80/tcp open http Microsoft IIS httpd 10.0 |_http-csrf: Couldn't find any CSRF vulnerabilities. |_http-dombased-xss: Couldn't find a

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
