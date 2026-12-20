---
id: challenge-jwt-authentication-bypass-via-weak-signing-key-9f6181
name: JWT authentication bypass via weak signing key
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via weak signing key! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [jwt authentication bypass via weak signing key, authentication_bypass, unknown, jwt, authentication, bypass, weak, signing, key]
tools: [john]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-43febccbf8af
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via weak signing key

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-43febccbf8af.json` (`TECH-63628A4A407B8E21`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via weak signing key
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that to token.dev, which is an online tool to encode or decode JWT: As you can see, the algorithm is HS256(HMAC + SHA-256), which uses an arbitrary, standalone string as the secret key. So, what if we know the secret key? If we know that, we can create JWTs with any header and payload values, then use the key to re-sign the token with Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# echo -n "eyJraWQiOiJiN2JiYzViMS1hYTNhLTQ1NDYtODFlZi1kNTdkYzRlN2JkYmQiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA0NDQ4MH0.6F8-9Bnb0sqQDK2iDVGiKrMFULKk58KRj6RBBu3kYDk" > JWT-3.txt

**Expected:** eyJraWQiOiJiN2JiYzViMS1hYTNhLTQ1NDYtODFlZi1kNTdkYzRlN2JkYmQiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA0NDQ4MH0.6F8-9Bnb0sqQDK2iDVGiKrMFULKk58KRj6RBBu3kYDk ... ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# john --wordlist=/opt/jwt.secrets.list JWT-3.txt [...] secret1 (?) [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
