---
id: challenge-jwt-authentication-bypass-via-flawed-signature-verification-64e42c
name: JWT authentication bypass via flawed signature verification
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via flawed signature verification! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [jwt authentication bypass via flawed signature verification, authentication_bypass, unknown, jwt, authentication, bypass, flawed, signature, verification]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8909cdcd6b07
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via flawed signature verification

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8909cdcd6b07.json` (`TECH-81B15C7655E9445D`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via flawed signature verification
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: Let's copy and paste to token.dev, which is an online tool that encode or decode JWTs. We can try to go to the admin panel(/admin): It's only available to user administrator. In the token.dev, let's change the payload's sub to administrator: Then, copy and paste the newly modified JWT string to our session cookie: And refresh the page: Hmm... Our session cookie is gone. Now, in the lab's background, it said: The server is insecurely configured to accept unsi

**Expected:** eyJraWQiOiJkODQ3YzY3OS1iNThjLTQyOTAtYWI5MC0xZjY0NWM0NDc0Y2YiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA0MjI0N30.q4Bw5Wtt55NN4ZVIHLihoqWxi2OPIIFXXIIR8uKfvoo-ehcW5Mz-k_HTBS5ZzpuCThyvtDYJRq_ADK2OLDQlBLgKjSIUkB26APQ-SCLI5Hmoj20PTS7dbNhFgcn-mekYFu5D1AxyBgPUYNC8hSToX87LjcgJAIBnPCUe-KHJFvjC2drBBXtkRWYvIN7NR_ZigfIgAW75aipS9GHPIUdxRct0l-KTmFuFcbXIBEuBzNy3YzOR1lTxXracMP355jB6asr069tRUZHfjUjBhjv1QvH9JX_5ND45kKNOjEj76JxPJx5FkQXbFB-UDw-kZ9SOc25cBihWkPNG1VIQ_mY9HA

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
