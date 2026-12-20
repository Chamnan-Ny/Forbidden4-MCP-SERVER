---
id: challenge-jwt-authentication-bypass-via-kid-header-path-traversal-60b7f3
name: JWT authentication bypass via kid header path traversal
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via kid header path traversal! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [jwt authentication bypass via kid header path traversal, path_traversal, unknown, jwt, authentication, bypass, kid, header, path, traversal]
tools: [python, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-e22d106a87bd
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via kid header path traversal

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e22d106a87bd.json` (`TECH-BAA60F96D1C3D80E`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via kid header path traversal
- path_traversal
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that to token.dev, which is encode or decode JWT string: As you can see, in the header's alg, it's using an algorithm called HS256(HMAC + SHA-256), which is a symmetric algorithm. In the lab's background, it said: In order to verify the signature, the server uses the kid parameter in JWT header to fetch the relevant key from its filesy Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# python3 Python 3.10.9 (main, Dec 7 2022, 13:47:07) [GCC 12.2.0] on linux Type "help", "copyright", "credits" or "license" for more information. >>> from base64 import b64encode >>> >>> print(b64encode(b'\x00')) b'AA=='

**Expected:** eyJraWQiOiI4ODJkMTIwMC02MTk1LTRkYzEtYTBmNS05NTMyMmUyYjBhMjEiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA1NDk2N30.7cv6vxO0J1BBocVXBQlmDrKdXDGKmQsvQ-4A7Du46PY

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
