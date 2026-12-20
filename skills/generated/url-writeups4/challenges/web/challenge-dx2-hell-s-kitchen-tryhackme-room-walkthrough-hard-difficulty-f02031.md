---
id: challenge-dx2-hell-s-kitchen-tryhackme-room-walkthrough-hard-difficulty-f02031
name: DX2: Hell’s Kitchen TryHackMe Room Walkthrough — Hard Difficulty
description: > Source: https://matsecurity.medium.com/dx2-hells-kitchen-tryhackme-room-walkthrough-hard-difficulty-87f4c9d0e421 [Tryhackme](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/tryhackme?source%3Dpost_page---header_tags--87f4c9d0e421------------------------------------------) [Tryhackme Walkthrough](https://translate.google.com/website?sl=auto&tl=en&hl=en&u=https://medium.com/tag/tryhackme-walkthrough?source%3Dpost_page---header_tags--87f4c9d0e421------------------------------------------) [Tryhackme Writeup](https://translate.google.com/website?sl=auto&tl=en&hl
category: web
triggers: [dx2 hell s kitchen tryhackme room walkthrough hard difficult, web, dx2, hell, kitchen, tryhackme, room, walkthrough, hard, difficulty]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-b68597e67655
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DX2: Hell’s Kitchen TryHackMe Room Walkthrough — Hard Difficulty

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-b68597e67655.json` (`TECH-575A964477F83E88`)
**Source validation:** `imported`

## When to use

- DX2: Hell’s Kitchen TryHackMe Room Walkthrough — Hard Difficulty
- web

## Steps

### 1. Step-by-Step Guide

### 1\. Initial Nmap Scan First, we start with an Nmap scan to identify open ports on the target system. This helps us understand what services are running and where we might find vulnerabilities. ### 2\. Enumerating JavaScript Files Next, we move on to enumerating a couple of JavaScript files on a web application. This is where things get interesting. We discover an API endpoint that’s vulnerable to SQL injection. By exploiting this vulnerability, we gain a set of credentials. ### 3\. Logging into Another Web Application With these credentials in hand, we log into another web application. Here, we find a websocket that’s vulnerable to command injection. We use this vulnerability to get a sh

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
