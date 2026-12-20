---
id: challenge-tryhackme-aoc-2024-side-quest-three-jaxafed-9250f8
name: TryHackMe: AoC 2024 Side Quest Three | jaxafed
description: > Source: https://jaxafed.github.io/posts/tryhackme-aoc2024_sidequest_three/ TryHackMe: AoC 2024 Side Quest Three TryHackMe: AoC 2024 Side Quest Three **Third Side Quest** started with exploiting an **IDOR** vulnerability on the web application associated with **Advent of Cyber Day 12** to access the details of a transaction that did not belong to us, finding the endpoint for the keycard in the transaction details and using it to disable the firewall. After that, by fuzzing a web server for directories, we discovered an endpoint with indexing enabled and a couple of files on it: a password lis
category: web
triggers: [tryhackme aoc 2024 side quest three jaxafed, tryhackme, web, aoc, side, quest, three, jaxafed]
tools: [curl]
artifacts: [.webp, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-14f2d9893d23
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: AoC 2024 Side Quest Three | jaxafed

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-14f2d9893d23.json` (`TECH-D202112DF7F66B77`)
**Source validation:** `imported`

## When to use

- TryHackMe: AoC 2024 Side Quest Three | jaxafed
- TryHackMe
- web

## Steps

### 1. Finding the Keycard __

While solving the`Advent of Cyber Day 12` challenge, we exploit a race condition to perform multiple transactions and transfer more funds than what is available to us, as follows: [](/images/tryhackme_aoc2024_sidequest_three/web_5000_dashboard.webp) ### Fuzzing For Directories __ If we fuzz this web application for directories, we discover the`/transactions` endpoint. __ ` 1 2 3 | $ ffuf -u 'http://10.10.122.98:5000/FUZZ' -w /usr/share/seclists/Discovery/Web-Content/raft-small-words.txt -mc all -t 100 -ic -fc 404 ... transactions [Status: 302, Size: 189, Words: 18, Lines: 6, Duration: 107ms] ---|--- ` Making a request to the `http://10.10.122.98:5000/transactions` URL, we get a message sayin

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Side Quest __

Just like the second side quest, we start the side quest by going to port`21337` to disable the firewall with the password on the keycard. [](/images/tryhackme_aoc2024_sidequest_three/web_21337_index.webp) ### Initial Enumeration __ We begin with an`nmap` scan. __ ` 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 | $ nmap -T4 -n -sC -sV -Pn -p- 10.10.14.175 Nmap scan report for 10.10.14.175 Host is up (0.086s latency). PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 8.9p1 Ubuntu 3ubuntu0.10 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 256 3c:a9:48:5e:52:6f:06:d6:3d:82:e9:cc:7b:c9:dd:dc (ECDSA) |_ 256 a6:a1:02:aa:74:d3:f0:5f:41:41:b1:1d:00:f3:31:68 (ED25519) 80/tcp open htt

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
