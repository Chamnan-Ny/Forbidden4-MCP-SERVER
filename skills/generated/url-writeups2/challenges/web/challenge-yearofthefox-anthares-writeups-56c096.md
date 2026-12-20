---
id: challenge-yearofthefox-anthares-writeups-56c096
name: YearOfTheFox - Anthares WriteUps
description: > Source: https://anthares101.com/TryHackMe%21/YearOfTheFox/ # YearOfTheFox [ ](/assets/resources/TryHackMe!/YearOfTheFox-resources.zip "Download resources") [Link to the room](https://tryhackme.com/room/yotf)
category: web
triggers: [yearofthefox - anthares writeups, web, yearofthefox, anthares, writeups]
tools: [curl]
artifacts: [.zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-069b43899863
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# YearOfTheFox - Anthares WriteUps

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-069b43899863.json` (`TECH-5DDF54AF2DD2B86E`)
**Source validation:** `imported`

## When to use

- YearOfTheFox - Anthares WriteUps
- web

## Steps

### 1. Enumeration

Let's start checking for open ports: ------------------------------------------------------------ Threader 3000 - Multi-threaded Port Scanner Version 1.0.7 A project by The Mayor ------------------------------------------------------------ Enter your target IP address or URL here: <MACHINE_IP> ------------------------------------------------------------ Scanning target <MACHINE_IP> Time started: 2021-05-20 11:21:53.011113 ------------------------------------------------------------ Port 80 is open Port 139 is open Port 445 is open Port scan completed in 0:00:19.643396 ------------------------------------------------------------ And now a typical `nmap` scan: ┌──(kali㉿kali)-[~] └─$ nmap -p80,

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Privesc

### User After some digging, i decided to use `linpeas` and check if i can see something interesting. This is what caught my attention: [+] Active Ports [i] https://book.hacktricks.xyz/linux-unix/privilege-escalation#open-ports tcp 0 0 127.0.0.53:53 0.0.0.0:* LISTEN - tcp 0 0 127.0.0.1:22 0.0.0.0:* LISTEN - <--- tcp 0 0 0.0.0.0:445 0.0.0.0:* LISTEN - tcp 0 0 0.0.0.0:139 0.0.0.0:* LISTEN - tcp6 0 0 :::445 :::* LISTEN - tcp6 0 0 :::139 :::* LISTEN - tcp6 0 0 :::80 :::* LISTEN - [+] Searching ssl/ssh files ListenAddress 127.0.0.1 ChallengeResponseAuthentication no --> /etc/hosts.allow file found, read the rules: /etc/hosts.allow Searching inside /etc/ssh/ssh_config for interesting info Host * S

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
