---
id: challenge-tryhackme-year-of-the-owl-55c35d
name: TryHackMe: Year Of The Owl
description: > Source: https://apjone.uk/tryhackme-year-of-the-owl/ TryHackMe: Year Of The Owl [https://tryhackme.com/room/yearoftheowl](https://tryhackme.com/room/yearoftheowl?ref=apjone.uk) by [MuirlandOracle](https://tryhackme.com/p/MuirlandOracle?ref=apjone.uk) # Enumeration Lets fire off `rustscan` $ rustscan -a owl -- -sC -sV -A -oA yearoftheowl -v .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. _____________________
category: web
triggers: [tryhackme year of the owl, tryhackme, web, year, owl]
tools: [nmap, nc, rustscan]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-f2d3603332bc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: Year Of The Owl

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-f2d3603332bc.json` (`TECH-C758A93306604910`)
**Source validation:** `imported`

## When to use

- TryHackMe: Year Of The Owl
- TryHackMe
- web

## Steps

### 1. 80 - HTTP

Redirects to `www.********` so updated `/etc/hosts` and get the below Just an owl.... nothing hidden with steg....

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. 443 - HTTPS

HTTPS appears to be the same as HTTP, nothing different from first glance...

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. 139 - RPC / 445 - SMB

enum4linux, smbclient and thunar not bringing anything back...

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. 3306 - MySQL

No access

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. 3389 - MS RDP

No access

**Expected:** Section objective confirmed; continue to the next documented step.

### 6. 5985 - HTTPAPI

Nothing to see here ...

**Expected:** Section objective confirmed; continue to the next documented step.

### 7. 47001 - HTTPAPI

Nothing to see here ... # Flag1 > User Flag Tried all sorts against the various servers without any joy and then got the hint _udp_ ...... tried scanning for open UDP ports and trying a few different things.... but after a couple of extends on the box _**RAGE QUIT**_ ..... picking it back up and finding out it was _snmp_ I run `onesixtyone` to find the community string ╰─⠠⠵ onesixtyone 10.10.24.181 -c /usr/share/seclists/Discovery/SNMP/snmp-onesixtyone.txt Scanning 1 hosts, 3219 communities 10.10.24.181 [openview] Hardware: Intel64 Family 6 Model 79 Stepping 1 AT/AT COMPATIBLE - Software: Windows Version 6.3 (Build 17763 Multiprocessor Free) Then `snmp-check` to enumerate the _snmp_ ╰─⠠⠵ snm

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
