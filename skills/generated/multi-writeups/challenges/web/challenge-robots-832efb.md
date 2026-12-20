---
id: challenge-robots-832efb
name: Robots
description: Visiting the website won't give you anything special but if you visit /robots you can see a list directories that are available to us. We can search for flag and we get this, /flag/UlN7UjBib3RzX2FyM19iNGR9. If you visit the url it gives 404 but we take the UlN7UjBib3RzX2FyM19iNGR9 and base64 decode it. we get the flag.
category: web
triggers: [robots, general, ritsec 2021]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-26555e6795b4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Robots

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-26555e6795b4.json` (`TECH-6E8AE56DB2D6B9AF`)
**Source validation:** `imported`

## When to use

- Robots
- general
- Ritsec 2021

## Steps

### 1. Solution

Visiting the website won't give you anything special but if you visit /robots you can see a list directories that are available to us. We can search for flag and we get this, /flag/UlN7UjBib3RzX2FyM19iNGR9. If you visit the url it gives 404 but we take the UlN7UjBib3RzX2FyM19iNGR9 and base64 decode it. we get the flag.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
