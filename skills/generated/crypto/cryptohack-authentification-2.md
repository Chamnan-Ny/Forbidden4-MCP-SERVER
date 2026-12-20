---
id: cryptohack-authentification-2
name: "Authentification 2"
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

# "Authentification 2"

> Draft from the CryptoHack archive. Review the solver and test before activation.

## Description

Damn, I'd forgotten to check the integrity...
  Good thing the intern pointed it out to me, he really is perfect! 😁

  Hint (released during the CTF) : there is an implementation error in the file gcm.py that you need to exploit to solve this challenge.

## Technique

`aes`

## Source

https://github.com/cryptohack/ctf_archive/tree/1782ba3da4033985a6e779c40fb188c124ed63f9/BreizhCTF2025_Authentification-2
