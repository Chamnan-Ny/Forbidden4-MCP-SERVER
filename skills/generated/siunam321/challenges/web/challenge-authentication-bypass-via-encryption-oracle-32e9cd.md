---
id: challenge-authentication-bypass-via-encryption-oracle-32e9cd
name: Authentication bypass via encryption oracle
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via encryption oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [authentication bypass via encryption oracle, authentication_bypass, unknown, authentication, bypass, encryption, oracle]
tools: [burpsuite, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1164d74a70cd
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Authentication bypass via encryption oracle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1164d74a70cd.json` (`TECH-C8B95B2F8FE410F9`)
**Source validation:** `imported`

## When to use

- Authentication bypass via encryption oracle
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: We also see that users can stay logged in: After logged in, a new cookie called stay-logged-in has been set. Hmm... Is there any way to decrypt that cookie value? After poking around the web site, I found something interesting: In all posts, users can leave comments. Let's take a look at the HTML form: As you can see, only the website field is not required. Let's try to leave some comments and intercept the request via Burp Suite's Repeater: When we send a valid Documented artifact: Comment: Name: Email: Website: Post Comment

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-11] └─# echo -n "Invalid email address: " | wc -m 23 ... AAAAAAAAAadministrator:1671605400893

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
