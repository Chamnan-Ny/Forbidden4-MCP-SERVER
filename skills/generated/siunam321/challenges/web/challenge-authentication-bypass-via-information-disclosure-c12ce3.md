---
id: challenge-authentication-bypass-via-information-disclosure-c12ce3
name: Authentication bypass via information disclosure
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Authentication bypass via information disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [authentication bypass via information disclosure, authentication_bypass, unknown, authentication, bypass, information, disclosure]
tools: [gobuster, dirb, burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-fc4ae9c42b6c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Authentication bypass via information disclosure

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-fc4ae9c42b6c.json` (`TECH-CCC57640684C855A`)
**Source validation:** `imported`

## When to use

- Authentication bypass via information disclosure
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: After using gobuster, we can see the admin panel is in /admin: However, when I reach there: Hmm... It only allows local users, which is using the localhost(127.0.0.1) IP address. But, when I change the method from GET to TRACE, something interesting happend: It has a custom HTTP header called X-Custom-IP-Authorization, which contain my IP address! Now, what if I also include that custom header in my request? I'm authenticated!! In Burp Suite, we can add that cust

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-4] └─# gobuster dir -u https://0aaf009f04cd8875c0660ff5003900a4.web-security-academy.net/ -w /usr/share/wordlists/dirb/common.txt [...] /Admin (Status: 401) [Size: 2348] /ADMIN (Status: 401) [Size: 2348] /admin (Status: 401) [Size: 2348]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
