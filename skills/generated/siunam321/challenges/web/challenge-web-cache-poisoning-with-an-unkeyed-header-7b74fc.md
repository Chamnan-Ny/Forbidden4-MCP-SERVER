---
id: challenge-web-cache-poisoning-with-an-unkeyed-header-7b74fc
name: Web cache poisoning with an unkeyed header
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed header! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning with an unkeyed header, xss, unknown, web, cache, poisoning, unkeyed, header]
tools: [burpsuite, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-0820b48cfb86
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning with an unkeyed header

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-0820b48cfb86.json` (`TECH-A3B16233855F3A16`)
**Source validation:** `imported`

## When to use

- Web cache poisoning with an unkeyed header
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web server is using web cache. We can try to exploit web cache poisoning. View source page: In here, this imported JavaScript is weird to me, as the src attribute is referring to a domain. After some fumbling, I found that the web application accepts unkeyed X-Forwarded-Host HTTP header: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basically adding a random GET parameter. We can Documented artifact:

**Expected:** we see that the web server is using web cache.

### 2. Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web server is using web cache. We can try to exploit web cache poisoning. View source page: In here, this imported JavaScript is weird to me, as the src attribute is referring to a domain. After some fumbling, I found that the web application accepts unkeyed X-Forwarded-Host HTTP header: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basically adding a random GET parameter. We can Documented artifact: ">

**Expected:** we see that the web server is using web cache.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
