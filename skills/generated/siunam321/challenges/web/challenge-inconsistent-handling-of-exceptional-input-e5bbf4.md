---
id: challenge-inconsistent-handling-of-exceptional-input-e5bbf4
name: Inconsistent handling of exceptional input
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Inconsistent handling of exceptional input! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [inconsistent handling of exceptional input, general, unknown, inconsistent, handling, exceptional, input]
tools: [strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b44a4a8f2c45
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Inconsistent handling of exceptional input

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b44a4a8f2c45.json` (`TECH-96EBECA4B8132DB6`)
**Source validation:** `imported`

## When to use

- Inconsistent handling of exceptional input
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Let's register an account: In here, we see that if we work for DontWannaCry, we need to use the dontwannacry.com domain to register an account. Let's go to the Email client: Our email address: attacker@exploit-0ac8007404fe8d4ac00a5898012700a1.exploit-server.net Now we can login as user attacker: In previous lab, we can change our email address in the My account page, but now we can't. Also, we knew that the admin panel is in /admin: But it's only available to DontWannaCry user. Hmm... Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-6] └─# echo -n "@dontwannacry.com" | wc -m 17 ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-6] └─# /opt/metasploit-framework/embedded/framework/tools/exploit/pattern_create.rb -l 238 Aa0Aa1Aa2Aa3Aa4Aa5Aa6Aa7Aa8Aa9Ab0Ab1Ab2Ab3Ab4Ab5Ab6Ab7Ab8Ab9Ac0Ac1Ac2Ac3Ac4Ac5Ac6Ac7Ac8Ac9Ad0Ad1Ad2Ad3Ad4Ad5Ad6Ad7Ad8Ad9Ae0Ae1Ae2Ae3Ae4Ae5Ae6Ae7Ae8Ae9Af0Af1Af2Af3Af4Af5Af6Af7Af8Af9Ag0Ag1Ag2

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-6] └─# /opt/metasploit-framework/embedded/framework/tools/exploit/pattern_create.rb -l 300 Aa0Aa1Aa2Aa3Aa4Aa5Aa6Aa7Aa8Aa9Ab0Ab1Ab2Ab3Ab4Ab5Ab6Ab7Ab8Ab9Ac0Ac1Ac2Ac3Ac4Ac5Ac6Ac7Ac8Ac9Ad0Ad1Ad2Ad3Ad4Ad5Ad6Ad7Ad8Ad9Ae0Ae1Ae2Ae3Ae4Ae5Ae6Ae7Ae8Ae9Af0Af1Af2Af3Af4Af5Af6Af7Af8Af9Ag0Ag1Ag2Ag3Ag4Ag5Ag6Ag7Ag8Ag9Ah0Ah1Ah2Ah3Ah4Ah5Ah6Ah7Ah8Ah9Ai0Ai1Ai2Ai3Ai4Ai5Ai6Ai7Ai8Ai9Aj0Aj1Aj2Aj3Aj4Aj5Aj6Aj7Aj8Aj9 ... ┌──(root🌸siunam)-[~/ctf/Port

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
