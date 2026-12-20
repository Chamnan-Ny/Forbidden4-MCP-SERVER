---
id: challenge-0xssrf-6f7794
name: 0xSSRF
description: This gives us an service which gives the ability to make the request to another website only using the http protocol. We can also see the Get Flag button on the navbar which redirects us to the flag but we get a message saying that we are not from the localhost. So we need SSRF to the localhost, but if you try http://127.0.0.1:3000/flag we don't get the flag. You can try various bypass for this, the one I used was http://0:3000/flag and this gave me the flag
category: web
triggers: [0xssrf, ssrf, heroctf 2021, xssrf]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-3a83d80dc1b5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# 0xSSRF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-3a83d80dc1b5.json` (`TECH-2AFEB2DB1F0F821D`)
**Source validation:** `imported`

## When to use

- 0xSSRF
- ssrf
- HeroCTF 2021

## Steps

### 1. Solution

This gives us an service which gives the ability to make the request to another website only using the http protocol. We can also see the Get Flag button on the navbar which redirects us to the flag but we get a message saying that we are not from the localhost. So we need SSRF to the localhost, but if you try http://127.0.0.1:3000/flag we don't get the flag. You can try various bypass for this, the one I used was http://0:3000/flag and this gave me the flag

**Expected:** gives us an service which gives the ability to make the request to another website only using the http protocol.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
