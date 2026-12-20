# CTF Crypto - Exotic Algebraic Structures (Part 2) - Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DFCFD43734BC715`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#asmuth-bloom-threshold-secret-sharing-via-crt-x-mas-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Instead of Shamir's polynomial interpolation, Asmuth-Bloom splits a secret S into shares (s_i, p_i) where each s_i = S mod p_i and p_i are pairwise-coprime primes. Recover S by applying the Chinese Remainder Theorem to any threshold number of shares.

## Concept

Apply the documented Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Instead of Shamir's polynomial interpolation, Asmuth-Bloom splits a secret S into shares (s_i, p_i) where each s_i = S mod p_i and p_i are pairwise-coprime primes. Recover S by app
- Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018)

## Tools

python, pycryptodome, sympy

## Phases

### analysis: Recognize Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018)

Instead of Shamir's polynomial interpolation, Asmuth-Bloom splits a secret S into shares (s_i, p_i) where each s_i = S mod p_i and p_i are pairwise-coprime primes. Recover S by applying the Chinese Remainder Theorem to any threshold number of shares.

### exploitation: Asmuth-Bloom Threshold Secret Sharing via CRT (X-MAS 2018)

Apply the documented asmuth-bloom threshold secret sharing via crt (x-mas 2018) technique with challenge-specific parameters and inspect the result.

```python
from sympy.ntheory.modular import crt
from Crypto.Util.number import long_to_bytes
# shares = [(s1,p1), (s2,p2), ..., (sk,pk)]
residues = [s for s, _ in shares]
moduli   = [p for _, p in shares]
S, M = crt(moduli, residues)
flag = long_to_bytes(int(S))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#asmuth-bloom-threshold-secret-sharing-via-crt-x-mas-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
