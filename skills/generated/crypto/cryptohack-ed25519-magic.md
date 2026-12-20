---
id: cryptohack-ed25519-magic
name: ed25519 magic
description: CryptoHack archive challenge (elliptic_curve); solver files referenced.
category: crypto
triggers: [elliptic curve]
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

# ed25519 magic

> Draft from the CryptoHack archive. Review the solver and test before activation.

## Description

Ed25519 is all the rage these days - it's fast, has small keys and signatures, and is designed to be robust against side-channel attacks. But the scheme has some magic as originally conceived.

## Technique

`elliptic_curve`

## Source

https://github.com/cryptohack/ctf_archive/tree/1782ba3da4033985a6e779c40fb188c124ed63f9/ICC2022_ed25519-magic
