---
id: challenge-different-ctf-d0c370
name: Different CTF
description: Start Machine MACHINE_IP ﻿Hello there We will tend to think differently in this room. In fact, we will understand that what we see is not what we think, and if you go beyond the purpose, you will disappear in the room, fall into a rabbit hole.﻿ Answer the questions below How many ports are open ? 2* What is the name of the secret directory ? /announcements*
category: osint
triggers: [different ctf, username_investigation, different ctf.md, different, ctf]
tools: [nmap, dirb, wget, netcat, python, file, cyberchef, ltrace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-729626fc21db
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Different CTF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-729626fc21db.json` (`TECH-00A8E53E60B24711`)
**Source validation:** `imported`

## When to use

- Different CTF
- username_investigation
- Different CTF.md

## Steps

### 1. Task 1 Basic scan

Start Machine MACHINE_IP ﻿Hello there We will tend to think differently in this room. In fact, we will understand that what we see is not what we think, and if you go beyond the purpose, you will disappear in the room, fall into a rabbit hole.﻿ Answer the questions below How many ports are open ? 2* What is the name of the secret directory ? /announcements*

**Expected:** ┌──(witty㉿kali)-[~/Downloads] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- Nmap? More like slowma

### 2. Task 2 Localhost

This place will be solved from inside after receiving a shell Answer the questions below Web flag ? <REDACTED_FLAG>* User flag ? <REDACTED_FLAG>* Root flag ? From HEX, To Base85 <REDACTED_FLAG>* [[Uranium CTF]]

**Expected:** download the 2 files ┌──(witty㉿kali)-[~] └─$ stegseek austrailian-bulldog-ant.jpg /home/witty/Downloads/wordlist.txt StegSeek 0.6 - https://github.com/RickdeJager/StegSeek [i] Found passphrase: "123adanaantinwar" [i] Original filename: "user-pass-ftp.txt". [i] Extracting to "austrailian-bulldog-ant.jpg.out". ┌──(witty㉿kali)-[~] └─$ cat austrailian-bulldog-ant.jpg.out RlRQLUxPR0lOClVTRVI6IGhha2FuZnRwClBBU1M6IDEyM2FkYW5hY3JhY2s= ┌──(witty㉿kali)-[~] └─$ echo "RlRQLUxPR0lOClVTRVI6IGhha2FuZnRwClBBU1M

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
