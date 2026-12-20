---
id: challenge-task-6-intro-to-nmap-6f09b4
name: TASK 6 - Intro to Nmap
description: Meet Eric in the hotel parking lot for Nmap know-how and scanning secrets. Help him connect to the wardriving rig on his motorcycle!
category: misc
triggers: [task 6 - intro to nmap, general, sans holiday hack challenge 2025, task, intro, nmap]
tools: [nmap, netcat, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-60964c7c151e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 6 - Intro to Nmap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-60964c7c151e.json` (`TECH-493FEEDD64403212`)
**Source validation:** `imported`

## When to use

- TASK 6 - Intro to Nmap
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

1) When run without any options, nmap performs a TCP port scan of the top 1000 ports. Run a default nmap scan of {target_ip} and see which port is open. 2) Sometimes the top 1000 ports are not enough. Run an nmap scan of all TCP ports on {target_ip} and see which port is open. 3) Nmap can also scan a range of IP addresses. Scan the range {target_ip} - {target_ip} and see which has a port open. 4) Nmap has a version detection engine, to help determine what services are running on a given port. Wh

**Expected:** Welcome to the Intro to Nmap terminal! We will learn some Nmap basics by running commands to answer the questions asked, which will guide us in finding and connecting to the wardriving rig's service. Run the command "hint" to receive a hint. ... elf@d62f7bc9fed1:~$ nmap {target_ip} Starting Nmap 7.80 ( https://nmap.org ) at 2025-11-07 15:10 UTC Nmap scan report for {target_ip} Host is up (0.000070s latency). Not shown: 999 closed ports PORT STATE SERVICE 8080/tcp open http-proxy Nmap done: 1 IP 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
