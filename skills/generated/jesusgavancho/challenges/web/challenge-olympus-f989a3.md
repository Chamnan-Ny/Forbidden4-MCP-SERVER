---
id: challenge-olympus-f989a3
name: Olympus (a24d03)
description: Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]
category: web
triggers: [olympus, sql_injection, unknown]
tools: [nmap, dirb, sqlmap, wget, netcat, python, file, john, ltrace]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1eca5a9804ca
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Olympus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1eca5a9804ca.json` (`TECH-F825AA16C58182F0`)
**Source validation:** `imported`

## When to use

- Olympus
- sql_injection
- Unknown

## Steps

### 1. Flag submission

Submit your flags here. Answer the questions below What is Flag 1? <REDACTED_FLAG>* What is Flag 2? <REDACTED_FLAG>* What is Flag 3? <REDACTED_FLAG>* What is Flag 4? The flag is located in /etc/ <REDACTED_FLAG>* [[Conti]]

**Expected:** ┌──(witty㉿kali)-[~/Downloads] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- Real hackers hack time

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
