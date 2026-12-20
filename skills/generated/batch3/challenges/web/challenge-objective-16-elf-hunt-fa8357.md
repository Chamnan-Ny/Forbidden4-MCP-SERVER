---
id: challenge-objective-16-elf-hunt-fa8357
name: OBJECTIVE 16 - Elf Hunt
description: _Completed by 14.56% of challenge participants_
category: web
triggers: [objective 16 - elf hunt, jwt, sans holiday hack challenge 2023, objective, elf, hunt]
tools: [cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-a36d0542d7f1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 16 - Elf Hunt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-a36d0542d7f1.json` (`TECH-5786E65A5E114EB0`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 16 - Elf Hunt
- jwt
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

The hints make this one quite straightforward to complete. Upon loading the game and opening developer tools we see that we are given a cookie called ElfHunt_JWT. This cookie looks something like this: From the objective hints and the name of the cookie we can safely assume that this is a JSON Web Token (JWT) and looking at the source code for main.js we can see that the JWT is being split into three parts with the ‘.’ Acting as a delimiter. The inline comments conveniently let us know that the

```bash
function parseJwtPayload(token) {
  // Split the JWT into its three parts
  const parts = token.split('.');
  // The payload is the second part. We decode it from base64 and parse the JSON
  try {
```

**Expected:** eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJzcGVlZCI6LTUwMH0.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
