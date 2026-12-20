---
id: challenge-host-validation-bypass-via-connection-state-attack-6c8744
name: Host validation bypass via connection state attack
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Host validation bypass via connection state attack! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆
category: web
triggers: [host validation bypass via connection state attack, ssrf, unknown, host, validation, bypass, connection, state, attack]
tools: [burpsuite]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8d31909fe837
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Host validation bypass via connection state attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8d31909fe837.json` (`TECH-C578C0AB3B11D950`)
**Source validation:** `imported`

## When to use

- Host validation bypass via connection state attack
- ssrf
- Unknown

## Steps

### 1. Exploitation

Home page: Now, we can try to modify the Host HTTP header in Burp Repeater: However, it redirects me to the lab domain. What if I supply multiple Host header? Duplicate header names are not allowed. How about indenting HTTP headers with a space character? Hmm... Still the same. In the lab's background, it said: This lab is vulnerable to routing-based SSRF via the Host header. Although the front-end server may initially appear to perform robust validation of the Host header, it makes assumptions

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
