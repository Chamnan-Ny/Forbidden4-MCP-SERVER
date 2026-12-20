---
id: challenge-scripts-and-formulas-0afa59
name: Scripts and Formulas
description: Public ctf 11 write-up for Scripts and Formulas.
category: forensics
triggers: [scripts and formulas, general, ctf 11, scripts, formulas]
tools: [netcat, strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-d03bfef81904
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Scripts and Formulas

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-d03bfef81904.json` (`TECH-14DC378F21C07F3E`)
**Source validation:** `imported`

## When to use

- Scripts and Formulas
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 在 vbs 脚本中，得到这个链接

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: 但是由于题目限制，现在这个 Google Docs 已经无法访问，可以参考 [Hack the Box Business CTF 2023 - Write Up 'Scripts and Formulas' - Personal Blog](https://fwieser.de/posts/2307-writeup-htb-business-ctf/) 为了得知具体发生了什么，可以查看 `Microsoft-Windows-PowerShell%4Operational.evtx` 从中得到

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ## 连接容器

### 5. Documented command 5

Run the documented command 5 and inspect its output.

### 6. Documented command 6

Run the documented command 6 and inspect its output.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
