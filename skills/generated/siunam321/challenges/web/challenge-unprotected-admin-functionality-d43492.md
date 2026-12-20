---
id: challenge-unprotected-admin-functionality-d43492
name: Unprotected admin functionality
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Unprotected admin functionality! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [unprotected admin functionality, general, unknown, unprotected, admin, functionality]
tools: [curl]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-028e525de02b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Unprotected admin functionality

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-028e525de02b.json` (`TECH-719B0E3BF8890431`)
**Source validation:** `imported`

## When to use

- Unprotected admin functionality
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's enumerate this website! robots.txt: In robots.txt, we can see that it's disallowing all bots to index /administrator-panel! How about we can directly access to that admin panel?? Hmm... Looks like we can! Let's delete user carlos! Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Access-Control/AC-1] └─# curl https://0a4e00f2031a5e0fc2357d45006100d2.web-security-academy.net/robots.txt User-agent: * Disallow: /administrator-panel

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
