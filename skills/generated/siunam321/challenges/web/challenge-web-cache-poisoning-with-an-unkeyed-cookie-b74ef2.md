---
id: challenge-web-cache-poisoning-with-an-unkeyed-cookie-b74ef2
name: Web cache poisoning with an unkeyed cookie
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed cookie! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web cache poisoning with an unkeyed cookie, xss, unknown, web, cache, poisoning, unkeyed, cookie]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7ecd7495c99a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web cache poisoning with an unkeyed cookie

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7ecd7495c99a.json` (`TECH-A2CFB82BA346E2D8`)
**Source validation:** `imported`

## When to use

- Web cache poisoning with an unkeyed cookie
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: We also see that there is a JavaScript code. In the second request, it'll set a new cookie called fehost, with the value of frontend in the above JavaScript code. Now, let's test if can we control the frontend key's value by modifying the fehost cookie: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basica

**Expected:** [...] data = { "host":"0a1d00f203641c33c0c9181100f000ca.web-security-academy.net", "path":"/", "frontend":"prod-cache-01" } [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
