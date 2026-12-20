---
id: challenge-baby-auth-2a86a2
name: baby auth
description: Public ctf 11 write-up for baby auth.
category: web
triggers: [baby auth, general, ctf 11, baby, auth]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-ea0c8976f13e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# baby auth

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-ea0c8976f13e.json` (`TECH-F0E4BAEA002AA3C1`)
**Source validation:** `imported`

## When to use

- baby auth
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: PHPSESSID:"eyJ1c2VybmFtZSI6IjEyMyJ9"

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {"username":"123"}

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** {"username":"admin"} eyJ1c2VybmFtZSI6ImFkbWluIn0=

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
