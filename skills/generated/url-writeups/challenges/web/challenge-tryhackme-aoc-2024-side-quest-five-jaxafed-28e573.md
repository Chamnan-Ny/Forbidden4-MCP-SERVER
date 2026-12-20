---
id: challenge-tryhackme-aoc-2024-side-quest-five-jaxafed-28e573
name: TryHackMe: AoC 2024 Side Quest Five | jaxafed
description: > Source: https://jaxafed.github.io/posts/tryhackme-aoc2024_sidequest_five/ TryHackMe: AoC 2024 Side Quest Five TryHackMe: AoC 2024 Side Quest Five **Fifth Side Quest** started with hacking a game on **Advent of Cyber Day 19** using **Frida** and reverse-engineering a library it uses to discover the keycard with the password, which we then used to disable the firewall. After that, we used **zone transfer** to discover a couple of hosts. By abusing an **XSS** vulnerability on one of the hosts, we enumerated an internal web application, which led us to discovering a **Node** package it used. Fin
category: web
triggers: [tryhackme aoc 2024 side quest five jaxafed, tryhackme, web, aoc, side, quest, five, jaxafed]
tools: [nc]
artifacts: [.so, .webp]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-7130fd710789
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: AoC 2024 Side Quest Five | jaxafed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-7130fd710789.json` (`TECH-A970B2BAECA8C115`)
**Source validation:** `imported`

## When to use

- TryHackMe: AoC 2024 Side Quest Five | jaxafed
- TryHackMe
- web

## Steps

### 1. Finding the Keycard __

For solving the`Advent of Cyber Day 19` challenge, we use **Frida** to hook into functions called from `libaocgame.so` to hack a game. Running the program with `frida-trace` to trace all the functions called from `libaocgame.so`, apart from the functions used in the task, we notice one more function: `_Z14create_keycardPKc`. __ ` 1 2 3 4 5 6 7 | ubuntu@tryhackme:~/Desktop/TryUnlockMe$ frida-trace ./TryUnlockMe -i 'libaocgame.so!*' Instrumenting... _Z17validate_purchaseiii: Loaded handler at "/home/ubuntu/Desktop/TryUnlockMe/__handlers__/libaocgame.so/_Z17validate_purchaseiii.js" _Z7set_otpi: Loaded handler at "/home/ubuntu/Desktop/TryUnlockMe/__handlers__/libaocgame.so/_Z7set_otpi.js" _Z14cr

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Side Quest __

As usual, we start the side quest by visiting`http://10.10.165.202:21337/` and disabling the firewall using the password from the keycard. [](/images/tryhackme_aoc2024_sidequest_five/web_21337_index.webp) ### Initial Enumeration __ We begin with an`nmap` scan. __ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 | $ nmap -T4 -n -sC -sV -Pn -p- 10.10.165.202 Starting Nmap 7.94SVN ( https://nmap.org ) at 2024-12-26 15:07 UTC Nmap scan report for 10.10.165.202 Host is up (0.098s latency). Not shown: 65530 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 9.6p1 Ubuntu 3ubuntu13.5 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 1e:27:10:bd:91:eb:8f:33:5c:83:67:31

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
