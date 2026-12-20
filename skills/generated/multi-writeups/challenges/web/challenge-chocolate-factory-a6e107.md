---
id: challenge-chocolate-factory-a6e107
name: Chocolate Factory (bbbcfb)
description: Write-up for Tryhackme room name Chocolate Factory. Difficulty Level - Easy Start with Nmap scan as usual. FTP login allow anonymous login, so we can log in and check for available files. download the "gum\_room.jpg" and extract the data inside the image. as name mention content is base64 encoded. to decode this command looks like it is "/etc/passwd" file. using john we can easily crack the hash when we try to login SSH with these credential it won't work, we need to login in web site using this credential. when we login to website it let enter commands, using that we can easily get a reverse 
category: web
triggers: [chocolate factory, general, unknown, chocolate, factory]
tools: [nmap, strings, file, john]
artifacts: [.jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: munazzir-tryhackme-writeup-49ed4a7a7fe7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Chocolate Factory

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-49ed4a7a7fe7.json` (`TECH-F0B2D897C45719DF`)
**Source validation:** `imported`

## When to use

- Chocolate Factory
- general
- Unknown

## Steps

### 1. Privilege Escalation

initial information gather with available tools using VI we can easily escalate you can view methods in here GTFO.

**Expected:** sudo vi -c ':!/bin/sh' /dev/null

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
