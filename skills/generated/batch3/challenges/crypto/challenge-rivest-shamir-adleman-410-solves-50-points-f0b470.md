---
id: challenge-rivest-shamir-adleman-410-solves-50-points-f0b470
name: Rivest-Shamir-Adleman, 410 solves, 50 points)
description: Plug everything into the RSA calculator and get the flag.
category: crypto
triggers: [rivest-shamir-adleman 410 solves 50 points, rsa, 2023 buckeye ctf, rivest-shamir-adleman, solves, points]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-37f517886e61
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Rivest-Shamir-Adleman, 410 solves, 50 points)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-37f517886e61.json` (`TECH-0D06C4F3DE373127`)
**Source validation:** `imported`

## When to use

- Rivest-Shamir-Adleman, 410 solves, 50 points)
- rsa
- 2023 Buckeye CTF

## Steps

### 1. Introduction

We are given a Python program. Documented artifact: message = b"[REDACTED]" m = int.from_bytes(message, "big") p = 3782335750369249076873452958462875461053 q = 9038904185905897571450655864282572131579 e = 65537 n = p * q et = (p - 1) * (q - 1) d = pow(e, -1, et) c = pow(m, e, n) print(f"e = {e}") print(f"n = {n}") print(f"c = {c}") # OUTPUT: # e = 65537 # n = 34188170446514129546929337540073894418598952490293570690399076531159358605892687 # c = 414434392594516328988574008345806048885100152020577370739169085961419826266692

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
