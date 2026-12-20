---
id: crypto-category-overview
name: Crypto category workflow
description: Category-level cryptography workflow: encodings, classical ciphers, RSA/ECC/DH analysis, symmetric modes, PRNG weaknesses, and implementation mistakes.
category: crypto
version: 1.0.0
level: category
triggers: [crypto, rsa, aes, xor, cipher, diffie, nonce, hash]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Crypto category workflow

## Workflow

1. Normalize encodings and identify primitive/parameters from the artifact or oracle.
2. Analyze mathematical structure and implementation mistakes before brute force; test small-factor, reuse, oracle, and lattice hypotheses.
3. Decrypt/derive the secret, preserve the recipe transform history, and verify the recovered flag.
