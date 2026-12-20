---
id: challenge-data-breach-421994
name: Data Breach
description: Oh no! Geno’s email was involved in a data breach! What was his password?
category: osint
triggers: [data breach, social_media_osint, ritsec 2021, data, breach]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: blackviking27-ctfs-a1ed2ddf4f11
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Data Breach

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-a1ed2ddf4f11.json` (`TECH-5561F26C880A9F09`)
**Source validation:** `imported`

## When to use

- Data Breach
- social_media_osint
- Ritsec 2021

## Steps

### 1. Solution

WE have geno's email incogeno@gmail.com. From linkedin profile we can find a link to personal website which has link to many other social platforms. Thry did not have anything useful. If you go to haveIbeenpawned and searched for the email you would get result saying that it wasn't involved in a leak. Now if you google "incogeno@gmail.com." (with double quotes), you will get a single link which has the password for the user

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
