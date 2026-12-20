# CTF Crypto - Exotic Algebraic Structures - Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B62153B518F43979`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#format-preserving-encryption-feistel-brute-force-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(tokencrypt): Format-preserving encryption (FPE) using a Feistel network with a small round key. The 96-bit key splits into three components with different roles: a brute-forceable core, a GF(2) mixing matrix, and an affine offset.

## Concept

Apply the documented Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- (tokencrypt): Format-preserving encryption (FPE) using a Feistel network with a small round key. The 96-bit key splits into three components with different roles: a brute-forceable
- Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026)

## Tools

python, numpy

## Phases

### analysis: Recognize Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026)

(tokencrypt): Format-preserving encryption (FPE) using a Feistel network with a small round key. The 96-bit key splits into three components with different roles: a brute-forceable core, a GF(2) mixing matrix, and an affine offset.

### exploitation: Format-Preserving Encryption Feistel Brute-Force (BSidesSF 2026)

Apply the documented format-preserving encryption feistel brute-force (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np

def feistel_encrypt(pt_24bit, s, rounds=3):
    """24-bit Feistel with 16-bit round key s."""
    L, R = pt_24bit >> 12, pt_24bit & 0xFFF
    for r in range(rounds):
        f = (R * s + r) & 0xFFF  # Round function (example)
        L, R = R, L ^ f
    return (L  known_cts is affine over GF(2)
    # Build system: for each bit position, collect equations
    # If consistent -> found correct s, solve for M and b24
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#format-preserving-encryption-feistel-brute-force-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
