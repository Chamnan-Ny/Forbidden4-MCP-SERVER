---
id: cryptohack-oofbleck
name: Oofbleck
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

# Oofbleck

> Draft from the CryptoHack archive. Review the solver and test before activation.

## Description

Some of the block cipher modes of operation are pretty vulnerable, which includes but not limited to padding oracle in CBC, key-recovery attacks with repeated nonces in GCM and _Zerologon_ in CFB8... What about OFB?

## Technique

`aes`

## Source

https://github.com/cryptohack/ctf_archive/tree/1782ba3da4033985a6e779c40fb188c124ed63f9/firebird2021-oofbleck
