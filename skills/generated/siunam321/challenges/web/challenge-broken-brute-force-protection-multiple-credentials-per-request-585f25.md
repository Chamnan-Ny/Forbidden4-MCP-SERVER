---
id: challenge-broken-brute-force-protection-multiple-credentials-per-request-585f25
name: Broken brute-force protection, multiple credentials per request
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Broken brute-force protection, multiple credentials per request! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [broken brute-force protection multiple credentials per reque, general, unknown, broken, brute-force, protection, multiple, credentials, per, request]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-630c33977ddb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Broken brute-force protection, multiple credentials per request

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-630c33977ddb.json` (`TECH-0DAC833AAC77A4B2`)
**Source validation:** `imported`

## When to use

- Broken brute-force protection, multiple credentials per request
- general
- Unknown

## Steps

### 1. Exploitation

Login page: Let's try to trigger the brute force protection: If we entered incorrect password 4 times, the application will block our IP address. Burp Suite HTTP history: In here, we can see that the login credentails is in JSON format. However, in JSON, we can send an array to a key via []! For example: Armed with above information, we can see an array of passwords! We're user carlos! Documented artifact: { "username":"carlos", "password":[ "123456" "password" "12345678" "..." ], "":"" }

### 2. Exploitation (command 2)

Login page: Let's try to trigger the brute force protection: If we entered incorrect password 4 times, the application will block our IP address. Burp Suite HTTP history: In here, we can see that the login credentails is in JSON format. However, in JSON, we can send an array to a key via []! For example: Armed with above information, we can see an array of passwords! We're user carlos! Documented artifact: { "username":"carlos", "password":[ "123456", "password", "12345678", "qwerty", "123456789", "12345", "1234", "111111", "1234567", "dragon", "123123", "baseball", "abc123", "football", "monkey", "letmein", "shadow", "master", "666666", "qwertyuiop", "123321", "mustang", "1234567890", "michael", "654321", "superman", "1qaz2wsx", "7777777", "121212", "000000", "qazwsx", "123qwe", "killer", "trustno1", "jordan", "jennifer", "zxcvbnm", "asdfgh", "hunter", "buster", "soccer", "harley", "batman", "andrew", "tigger", "sunshine", "iloveyou", "2000", "charlie", "robert", "thomas", "hockey", "

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
