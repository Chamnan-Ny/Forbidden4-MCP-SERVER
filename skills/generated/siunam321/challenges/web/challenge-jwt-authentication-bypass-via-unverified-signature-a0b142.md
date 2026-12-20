---
id: challenge-jwt-authentication-bypass-via-unverified-signature-a0b142
name: JWT authentication bypass via unverified signature
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via unverified signature! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [jwt authentication bypass via unverified signature, authentication_bypass, unknown, jwt, authentication, bypass, unverified, signature]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8c87633c02a8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via unverified signature

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8c87633c02a8.json` (`TECH-2A3CC559A06E0B3B`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via unverified signature
- authentication_bypass
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: As you can see, this session cookie is a JWT(JSON Web Token), as a JWT consists of 3 parts: a header, a payload, and a signature. They are each separated by a dot. Let's copy and paste that to token.dev, which is an online tool that encode or decode JWTs: As you can see, in the header part, the signature's algorithm is RS256(RSA + SHA-256), and it has a kid(Key ID). In the payload part, it has an issuer(portswigger), subject(wiener), and expires(1672040815). Documented artifact: eyJraWQiOiI0NWQyYmU4Zi03MmNjLTRiYjQtOGQyNy1jY2FmODU0MjA5Y2UiLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA0MDgxNX0.oMDhwyF-Cd6DxHjPxlfZ1_7PJqLT-6PtDaNXtZs2bFVN3HvIS_xidTq8KX7OuQGSng9FtZhijD_DV16Xw0axAMasA4_Gqj3rBqUEE_I_KVt51qQ1VvDMxcx4mhQGi_wGXs3oyv8_Rhiz4uYHvryKDL5mS7AWzmL-ObmhWc3XOhzZ8TsksZkRMjiIJ3vKhIIhqtX8P-NLEp8k-eY0CR9OcVQAFzhirYD97Ul4b3aD05DY6qD_bKycL8hbGKP9vYKLwUuPH08MTVZGkk77ggGzvKbWcEV2hxZt6KF_XOQx3NBTotR_Ds-slBtd-XmpSgtmIeSMM

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
