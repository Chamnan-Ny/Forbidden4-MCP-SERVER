---
id: cryptohack-maybe-someday
name: Maybe Someday
description: CryptoHack archive challenge (diffie_hellman); solver files referenced.
category: crypto
triggers: [diffie hellman]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_type: cryptohack_archive
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---

# Maybe Someday

> Draft from the CryptoHack archive. Review the solver and test before activation.

## Description

Find a collision for my hash algorithm! It is basically military-graded: The output is 256-bit long, and discrete log is hard! I even made it harder such that you don't even have the public parameters!

## Technique

`diffie_hellman`

## Source

https://github.com/cryptohack/ctf_archive/tree/1782ba3da4033985a6e779c40fb188c124ed63f9/googlectf2022-maybe-someday
