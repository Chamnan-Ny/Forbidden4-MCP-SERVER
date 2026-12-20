---
id: challenge-intro-to-offensive-security-157da4
name: Intro to Offensive Security
description: Hack your first website (legally in a safe environment) and experience an ethical hacker's job.
category: web
triggers: [intro to offensive security, general, unknown, intro, offensive, security]
tools: [gobuster]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-2bfa3ced3070
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Intro to Offensive Security

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-2bfa3ced3070.json` (`TECH-2E70A53780E89B5C`)
**Source validation:** `imported`

## When to use

- Intro to Offensive Security
- general
- Unknown

## Steps

### 1. Hacking your first machine

Start Machine ﻿﻿﻿Before going into cyber security careers and what offensive security is, let's get you hacking (and yes, its legal, all exercises are fake simulations) Your first hack Click the "Start Machine" button. Once loaded in Split View in your browser, you will have access to a machine you'll use to hack a fake bank application called FakeBank. If you don't see the machine appear, use the blue Show Split View button on the top-right of this page. We will use a command-line application c

**Expected:** ubuntu@tryhackme:~/Desktop$ gobuster -u http://fakebank.com -w wordlist.txt dir ===================================================== Gobuster v2.0.1 ===================================================== [+] Mode : dir [+] Url/Domain : http://fakebank.com/ [+] Threads : 10 [+] Wordlist : wordlist.txt [+] Status codes : 200,204,301,302,307,403 [+] Timeout : 10s ===================================================== 2022/04/11 18:23:28 Starting gobuster =============================================

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
