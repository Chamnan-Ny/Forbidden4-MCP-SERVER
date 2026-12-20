---
id: challenge-mind-your-ps-and-qs-318701
name: Mind your Ps and Qs
description: Factordb is a database of factorised numbers. We could try out n:
category: crypto
triggers: [mind your ps and qs, rsa, unknown, mind]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-ad2f21ceb72a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Mind your Ps and Qs

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-ad2f21ceb72a.json` (`TECH-9892A18CF8153B20`)
**Source validation:** `imported`

## When to use

- Mind your Ps and Qs
- rsa
- Unknown

## Steps

### 1. Values

We have been given the following values: Documented artifact: Decrypt my super sick RSA: c: 843044897663847841476319711639772861390329326681532977209935413827620909782846667 n: 1422450808944701344261903748621562998784243662042303391362692043823716783771691667 e: 65537

### 2. Values (command 2)

We have been given the following values: Documented artifact: C = ciphertext p and q = prime numbers n = p * q phi = (p-1) * (q-1) e = some number that 1 < e < phi and gcd(e,phi) == 1 d = e^(-1) mod phi

### 3. Factor db

Factordb is a database of factorised numbers. We could try out n: Documented artifact: n = 2159947535959146091116171018558446546179 * 658558036833541874645521278345168572231473

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
