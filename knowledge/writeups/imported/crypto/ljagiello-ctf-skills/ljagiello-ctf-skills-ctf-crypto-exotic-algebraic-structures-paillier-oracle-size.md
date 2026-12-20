# CTF Crypto - Exotic Algebraic Structures - Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7F3B17BBE1B3EFE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#paillier-oracle-size-bypass-via-ciphertext-factoring-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When a Paillier decryption oracle rejects messages exceeding a size limit (e.g., >2000 bits), exploit the homomorphic property to factor the encrypted flag into smaller pieces:

## Concept

Apply the documented Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- When a Paillier decryption oracle rejects messages exceeding a size limit (e.g., >2000 bits), exploit the homomorphic property to factor the encrypted flag into smaller pieces:
- Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025)

When a Paillier decryption oracle rejects messages exceeding a size limit (e.g., >2000 bits), exploit the homomorphic property to factor the encrypted flag into smaller pieces:

### exploitation: Paillier Oracle Size Bypass via Ciphertext Factoring (BSidesSF 2025)

Apply the documented paillier oracle size bypass via ciphertext factoring (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

def paillier_sub(c, plaintext_sub, n):
    """Compute E(m - plaintext_sub) from E(m) using homomorphic property"""
    n2 = n * n
    # E(-plaintext_sub) = E(n - plaintext_sub) = (n+1)^(n-plaintext_sub) * r^n mod n^2
    neg_enc = pow(n + 1, n - plaintext_sub, n2)
    return (c * neg_enc) % n2

# Binary search for flag value using oracle
def recover_flag(enc_flag, n, oracle_decrypt):
    low, high = 0, n
    while high - low > 1:
        mid = (low + high) // 2
        test_ct = paillier_sub(enc_flag, mid, n)
        result = oracle_decrypt(test_ct)
        if result  mid)
            low = mid
        else:  # Negative (flag < mid, wraps around)
            high = mid
    return low
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#paillier-oracle-size-bypass-via-ciphertext-factoring-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
