# CTF Crypto - Advanced Mathematical Attacks - Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88B934D61A50C655`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#baby-step-giant-step-for-sparselow-hamming-weight-exponents-sec-t-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

DLP where the exponent is known to have low Hamming weight -- e.g., at most k=11 bits set in a 128-bit exponent. Split the exponent into two halves e = e1 * 2^64 + e2. Precompute baby steps for all e1 values with ⌊k/2⌋ = 5 bits set, then do giant steps for all e2 values with ⌈k/2⌉ = 6 bits set.

## Concept

Apply the documented Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- DLP where the exponent is known to have low Hamming weight -- e.g., at most k=11 bits set in a 128-bit exponent. Split the exponent into two halves e = e1 * 2^64 + e2. Precompute b
- Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017)

## Tools

python

## Phases

### analysis: Recognize Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017)

DLP where the exponent is known to have low Hamming weight -- e.g., at most k=11 bits set in a 128-bit exponent. Split the exponent into two halves e = e1 * 2^64 + e2. Precompute baby steps for all e1 values with ⌊k/2⌋ = 5 bits set, then do giant steps for all e2 values with ⌈k/2⌉ = 6 bits set.

### exploitation: Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017)

Apply the documented baby-step giant-step for sparse/low hamming weight exponents (sec-t ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
from itertools import combinations
from math import comb

# Parameters: g^x = a (mod p), x has at most k=11 bits set in 128 bits
# Split: x = x1 * 2^64 + x2, where x1 has 5 bits set, x2 has 6 bits set
half = 64
k_low, k_high = 5, 6

# Baby step: g^(x1 * 2^64) for all x1 with k_low bits set
baby = {}
for bit_positions in combinations(range(half), k_low):
    x1 = sum(1 << b for b in bit_positions)
    val = pow(g, x1 * (2**half), p)
    baby[val] = x1

# Giant step: check if a * g^(-x2) is in baby table
# a = g^x = g^(x1*2^64) * g^x2, so g^(x1*2^64) = a * g^(-x2)
g_inv = pow(g, -1, p)
for bit_positions in combinations(range(half), k_high):
    x2 = sum(1 << b for b in bit_positions)
    candidate = (a * pow(g_inv, x2, p)) % p
    if candidate in baby:
        x1 = baby[candidate]
        x = x1 * (2**half) + x2
        assert pow(g, x, p) == a
        print(f"Found exponent: {x}")
        break
```

### analysis: Baby-Step Giant-Step for Sparse/Low Hamming Weight Exponents (SEC-T CTF 2017) (implementation 2)

Apply the documented baby-step giant-step for sparse/low hamming weight exponents (sec-t ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Check Hamming weight of recovered exponent
assert bin(x).count('1') <= 11
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#baby-step-giant-step-for-sparselow-hamming-weight-exponents-sec-t-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
