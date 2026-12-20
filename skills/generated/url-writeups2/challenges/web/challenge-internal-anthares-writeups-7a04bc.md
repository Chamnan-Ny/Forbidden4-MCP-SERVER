---
id: challenge-internal-anthares-writeups-7a04bc
name: Internal - Anthares WriteUps
description: > Source: https://anthares101.com/TryHackMe%21/Internal/ # Internal [ ](/assets/resources/TryHackMe!/Internal-resources.zip "Download resources") [Link to the room](https://tryhackme.com/room/internal) (Add `internal.thm` to `hosts` file before start!)
category: web
triggers: [internal - anthares writeups, web, internal, anthares, writeups]
tools: [curl]
artifacts: [.zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-0d4b8df4f7c5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Internal - Anthares WriteUps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-0d4b8df4f7c5.json` (`TECH-E52FDB5CD7B4C4B9`)
**Source validation:** `imported`

## When to use

- Internal - Anthares WriteUps
- web

## Steps

### 1. Let's start!

First lets try to get what ports are open: ------------------------------------------------------------ Threader 3000 - Multi-threaded Port Scanner Version 1.0.7 A project by The Mayor ------------------------------------------------------------ Enter your target IP address or URL here: internal.thm ------------------------------------------------------------ Scanning target internal.thm Time started: 2021-05-14 13:09:55.201429 ------------------------------------------------------------ Port 22 is open Port 80 is open Port scan completed in 0:00:20.447794 ------------------------------------------------------------ Nice, now the typical `nmap` scan: ┌──(kali㉿kali)-[~/Desktop/THM/Internal] └

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
