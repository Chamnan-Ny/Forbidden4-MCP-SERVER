---
id: challenge-intermediate-nmap-c10cb7
name: Intermediate Nmap
description: Welcome to my another writeup! In this TryHackMe Intermediate Nmap room, you can learn how to use nmap, netcat and ssh! Without further ado, let's dive in.
category: misc
triggers: [intermediate nmap, general, tryhackme, intermediate, nmap]
tools: [nmap, wget, netcat, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-9d631bd3f909
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intermediate Nmap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9d631bd3f909.json` (`TECH-7F332260AC9EA67F`)
**Source validation:** `imported`

## When to use

- Intermediate Nmap
- general
- TryHackMe

## Steps

### 1. Background

Can you combine your great nmap skills with other tools to log in to this machine? Difficulty: Easy Overall difficulty for me: Very easy Initial foothold: Very easy Privilege escalation: Very easy

**Expected:** You've learned some great nmap skills! Now can you combine that with other skills with netcat and protocols, to log in to this machine and find the flag? This VM MACHINE_IP is listening on a high port, and if you connect to it it may give you some information you can use to connect to a lower port commonly used for remote access!

### 2. Port 31337

Found SSH credentials! Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Intermediate_Nmap] └─# nc -nv $RHOSTS 31337 (UNKNOWN) [{target_ip}] 31337 (?) open In case I forget - user:pass ubuntu:{Redacted}

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
