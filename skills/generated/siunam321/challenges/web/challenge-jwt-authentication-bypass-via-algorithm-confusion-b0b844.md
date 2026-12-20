---
id: challenge-jwt-authentication-bypass-via-algorithm-confusion-b0b844
name: JWT authentication bypass via algorithm confusion
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via algorithm confusion! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [jwt authentication bypass via algorithm confusion, authentication_bypass, unknown, jwt, authentication, bypass, algorithm, confusion]
tools: [burpsuite, curl]
artifacts: [.json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-695d48d7c2b1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via algorithm confusion

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-695d48d7c2b1.json` (`TECH-AF7208F908E3775F`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via algorithm confusion
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. (Private key & public key) In the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to i Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# curl -s https://0a8900a103034d96c37942af005e00c5.web-security-academy.net/jwks.json | jq { "keys": [ { "kty": "RSA", "e": "AQAB", "use": "sig", "kid": "da5f15e1-402b-4132-810e-791058eed829", "alg": "RS256", "n": "rSKFd-fIzml9WYdlGZtLYX32IuQDXFRJekhycLKueKR1wQ-35E7P6h-3v_zV_d2K5PN2BIWmkQackscLtvR94VyvfXaWSwAEAUVr_fuo3Qi5xWtXlWmWTmsSoSKZPkbAYvDmdi09OPiqJPZddaGEAmg1iwM16ozSZFg1vVXmrmrJsuYvyEBHyf9r5DM9RvTgBi_Q4_Lgee8Q6xlG_xmwWEk

**Expected:** eyJraWQiOiJkYTVmMTVlMS00MDJiLTQxMzItODEwZS03OTEwNThlZWQ4MjkiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA1NjM3Nn0.THIoiiarYg4GBb07JpuxkXj37HgLH3WA_1XD1ACM76VMoID69f9VYDlD59iJ3HBwTdyLczsCt_6fmXUAKL2I0v3iyRiDssb5I80Vhj__pO95YwPLYnLurtxJq4XaMqHMJ5z9nBpbdlEvSOjm0Yp8esXB6T4DFIJvM9JjJGZZO7Tui5_68qH15wq2YWbScyfzcDwAeJXkIvpdBUG7NR_FgXh-UJvHhldlIhIdjfMj2VfdNJFK4H4DqhbcBge7_jYyHe5R20fCDC24TtFBonawWbUpsx85A1eg_PxxAJPLNpyJQpZ-ZiQRC3q6KQGEJMEcunp9xPbqhHb_WvHLK1P4Qw

### 2. Exploitation (command 2)

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. (Private key & public key) In the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to i Documented artifact: -----BEGIN PUBLIC KEY----- MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEArSKFd+fIzml9WYdlGZtL YX32IuQDXFRJekhycLKueKR1wQ+35E7P6h+3v/zV/d2K5PN2BIWmkQackscLtvR9 4VyvfXaWSwAEAUVr/fuo3Qi5xWtXlWmWTmsSoSKZPkbAYvDmdi09OPiqJPZddaGE Amg1iwM16ozSZFg1vVXmrmrJsuYvyEBHyf9r5DM9RvTgBi/Q4/Lgee8Q6xlG/xmw WEkEIVxfDl7/M4e7g2RJOhiWTHoXKPt6eTklHoTLa/8TSOfL/Vz7lUTPRPpo9nC8 0k1yrvAmrNaHYvWLi4AkBXkUpERuUwuq/9V8Wgdm3Rwd4h8TFLA901N+X+Ut6f0b swIDAQAB -----END PUBLIC KEY-----

**Expected:** eyJraWQiOiJkYTVmMTVlMS00MDJiLTQxMzItODEwZS03OTEwNThlZWQ4MjkiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA1NjM3Nn0.THIoiiarYg4GBb07JpuxkXj37HgLH3WA_1XD1ACM76VMoID69f9VYDlD59iJ3HBwTdyLczsCt_6fmXUAKL2I0v3iyRiDssb5I80Vhj__pO95YwPLYnLurtxJq4XaMqHMJ5z9nBpbdlEvSOjm0Yp8esXB6T4DFIJvM9JjJGZZO7Tui5_68qH15wq2YWbScyfzcDwAeJXkIvpdBUG7NR_FgXh-UJvHhldlIhIdjfMj2VfdNJFK4H4DqhbcBge7_jYyHe5R20fCDC24TtFBonawWbUpsx85A1eg_PxxAJPLNpyJQpZ-ZiQRC3q6KQGEJMEcunp9xPbqhHb_WvHLK1P4Qw

### 3. Exploitation (command 3)

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. (Private key & public key) In the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to i Documented artifact: LS0tLS1CRUdJTiBQVUJMSUMgS0VZLS0tLS0KTUlJQklqQU5CZ2txaGtpRzl3MEJBUUVGQUFPQ0FROEFNSUlCQ2dLQ0FRRUF0NEQ3NnJaOGhOOEcwNkJxV0Z4NAp1eEFFUXVHUENDZTI0c21UU0MzbGREYjFBaHNVT25Hc3c3U1JNSzBQbjJtbXdMM2RGQzN4VURqQ2JSL1dPVGc0CjFYRzh4TFh4akhNZ2o0RFFuWjhRYkFJL3ZJaFdjU3BEb2pEZEZoZ0MvU2tWdjM3QTVSTThjdXo4QThMaEZ6SkYKcWd4dU1wb2ZpV1J6dkE2NHJDNE1seGlMSXU1c2Z5c2t6NENmNkNHeWxJV1ZRSHNWa0NjaWFKTTUzMnJTVGN1ego5Um9QcWc4QjJ2UGk3NjBWdUttUGoxdWhyektQd0tJOE5kT0pMVXlmdHhZdExEVkdVbUhsM2UwTXJWL3MwaWJNClJ5a2lFZV

**Expected:** eyJraWQiOiJkYTVmMTVlMS00MDJiLTQxMzItODEwZS03OTEwNThlZWQ4MjkiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA1NjM3Nn0.THIoiiarYg4GBb07JpuxkXj37HgLH3WA_1XD1ACM76VMoID69f9VYDlD59iJ3HBwTdyLczsCt_6fmXUAKL2I0v3iyRiDssb5I80Vhj__pO95YwPLYnLurtxJq4XaMqHMJ5z9nBpbdlEvSOjm0Yp8esXB6T4DFIJvM9JjJGZZO7Tui5_68qH15wq2YWbScyfzcDwAeJXkIvpdBUG7NR_FgXh-UJvHhldlIhIdjfMj2VfdNJFK4H4DqhbcBge7_jYyHe5R20fCDC24TtFBonawWbUpsx85A1eg_PxxAJPLNpyJQpZ-ZiQRC3q6KQGEJMEcunp9xPbqhHb_WvHLK1P4Qw

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
