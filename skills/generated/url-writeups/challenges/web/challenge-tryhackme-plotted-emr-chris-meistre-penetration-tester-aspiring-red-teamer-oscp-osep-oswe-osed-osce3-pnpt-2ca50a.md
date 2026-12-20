---
id: challenge-tryhackme-plotted-emr-chris-meistre-penetration-tester-aspiring-red-teamer-oscp-osep-oswe-osed-osce3-pnpt-2ca50a
name: TryHackMe - Plotted-EMR – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | OSWE | OSED | OSCE3 | PNPT
description: > Source: https://chrismeistre.github.io/TryHackMe-Plotted-EMR/ # TryHackMe - Plotted-EMR It doesn’t feel like it’s often enough that `hard` rated rooms are released on Tryhackme, so when I see a new one pop up, I’m happy to take a stab at it. I enjoyed this room because of the privilege escalation that took a while to get right. There is a lot of enumeration to be done on this room, and when you’re about to give up because you’ve done so much enumeration already, just enumerate more. It feels like a small victory each time the enumeration comes up with something, besides a rabbit hole. The ro
category: web
triggers: [tryhackme - plotted-emr chris meistre penetration tester asp, tryhackme, web, plotted-emr, chris, meistre, penetration, tester, aspiring, red]
tools: [sqlmap, metasploit, nc, ssh, ftp]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-0d15cc8621c6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe - Plotted-EMR – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | OSWE | OSED | OSCE3 | PNPT

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-0d15cc8621c6.json` (`TECH-C9808E46777D86BC`)
**Source validation:** `imported`

## When to use

- TryHackMe - Plotted-EMR – Chris Meistre – Penetration Tester | Aspiring Red Teamer | OSCP | OSEP | O
- TryHackMe
- web

## Steps

### 1. Reproduce the writeup

> Source: https://chrismeistre.github.io/TryHackMe-Plotted-EMR/ # TryHackMe - Plotted-EMR It doesn’t feel like it’s often enough that `hard` rated rooms are released on Tryhackme, so when I see a new one pop up, I’m happy to take a stab at it. I enjoyed this room because of the privilege escalation that took a while to get right. There is a lot of enumeration to be done on this room, and when you’re about to give up because you’ve done so much enumeration already, just enumerate more. It feels like a small victory each time the enumeration comes up with something, besides a rabbit hole. The room is called Plotted-EMR, and is available at <https://tryhackme.com/room/plottedemr>. ### Port

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
