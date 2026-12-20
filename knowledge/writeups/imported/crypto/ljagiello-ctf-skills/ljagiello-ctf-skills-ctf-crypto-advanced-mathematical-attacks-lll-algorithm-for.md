# CTF Crypto - Advanced Mathematical Attacks - LLL Algorithm for Approximate GCD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2405411C5CAEF53F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#lll-algorithm-for-approximate-gcd
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Grinch's Cryptological Defense): Server gives hints h_i = f * p_i + n_i where f is the flag, p_i are small primes, n_i is small noise.

## Concept

Apply the documented LLL Algorithm for Approximate GCD technique when a challenge shows the same pattern.

## Objective

Apply the documented LLL Algorithm for Approximate GCD technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (Grinch's Cryptological Defense): Server gives hints h_i = f * p_i + n_i where f is the flag, p_i are small primes, n_i is small noise.
- LLL Algorithm for Approximate GCD

## Tools

python, sage, fpylll

## Phases

### analysis: Recognize LLL Algorithm for Approximate GCD

(Grinch's Cryptological Defense): Server gives hints h_i = f * p_i + n_i where f is the flag, p_i are small primes, n_i is small noise.

### exploitation: LLL Algorithm for Approximate GCD

Apply the documented lll algorithm for approximate gcd technique with challenge-specific parameters and inspect the result.

**Expected:** from fpylll import IntegerMatrix, LLL

# Collect 3 hints from server
# h_i = f * p_i + n_i (noise is small)
# Construct lattice where short vector reveals primes

M = IntegerMatrix.from_matrix([
    [1, 0, 0, h1],
    [0, 1, 0, h2],
    [0, 0, 1, h3],
    [0, 0, 0, -1]  # Scaling factor
])
LLL.reduction(M)
# Short vector contains p1, p2, p3
# Recover f = (h1 - n1) / p1

### analysis: LLL Algorithm for Approximate GCD (implementation 2)

Apply the documented lll algorithm for approximate gcd technique with challenge-specific parameters and inspect the result.

**Expected:** from sage.all import *

# Collect 3 hints from server
# h_i = f * p_i + n_i (noise is small)
# Construct lattice where short vector reveals primes

M = matrix(ZZ, [
    [1, 0, 0, h1],
    [0, 1, 0, h2],
    [0, 0, 1, h3],
    [0, 0, 0, -1]  # Scaling factor
])

reduced = M.LLL()
# Short vector contains p1, p2, p3
# Recover f = (h1 - n1) / p1

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#lll-algorithm-for-approximate-gcd

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
