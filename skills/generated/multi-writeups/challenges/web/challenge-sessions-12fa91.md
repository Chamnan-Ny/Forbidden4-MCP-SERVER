---
id: challenge-sessions-12fa91
name: Sessions
description: Visiting the website gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful. I looked at the source code of the page and found the creds for the page iroh:iroh After logging in, I looked around the page and found a link to flag but it was just a false link which just Rick rolls you(still can't believe they did that).I tried looking around for the flag but did not get anything. At the end I looked the cookies saved for this website by the browser and found this, sessiontoken=UlN7MG5seV9PbmVfczNzc2lvbl90b2szbn0=. I base64 decoded the valu
category: web
triggers: [sessions, general, ritsec 2021]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-23306c3fe502
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sessions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-23306c3fe502.json` (`TECH-4E9583102C6E10BA`)
**Source validation:** `imported`

## When to use

- Sessions
- general
- Ritsec 2021

## Steps

### 1. Solution

Visiting the website gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful. I looked at the source code of the page and found the creds for the page iroh:iroh After logging in, I looked around the page and found a link to flag but it was just a false link which just Rick rolls you(still can't believe they did that).I tried looking around for the flag but did not get anything. At the end I looked the cookies saved for this website by the

**Expected:** gives us an login page, since we don't know the creds we can try to bypass it with sql but it was not successful.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
