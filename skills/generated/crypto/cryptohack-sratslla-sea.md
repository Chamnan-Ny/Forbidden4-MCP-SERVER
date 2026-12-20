---
id: cryptohack-sratslla-sea
name: Sratslla SEA
description: CryptoHack archive challenge (aes); solver files referenced.
category: crypto
triggers: [aes]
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

# Sratslla SEA

> Draft from the CryptoHack archive. Review the solver and test before activation.

## Description

`AddRoundKey`, `SubBytes`, `ShiftRows` and `MixColumns` are four crucial components are AES. They are used to protect the world in 2021. I wonder what will happen if some of them is out of function.

## Technique

`aes`

## Source

https://github.com/cryptohack/ctf_archive/tree/1782ba3da4033985a6e779c40fb188c124ed63f9/hkcert2021-sratslla-sea
