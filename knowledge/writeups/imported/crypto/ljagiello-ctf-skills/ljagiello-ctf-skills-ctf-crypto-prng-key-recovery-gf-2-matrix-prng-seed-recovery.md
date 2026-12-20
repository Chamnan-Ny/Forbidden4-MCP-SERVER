# CTF Crypto - PRNG & Key Recovery - GF(2) Matrix PRNG Seed Recovery (0xFun 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C96E7E405B749009`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#gf2-matrix-prng-seed-recovery-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(BitStorm): PRNG using only XOR, shifts, and rotations is linear over GF(2).

## Concept

Apply the documented GF(2) Matrix PRNG Seed Recovery (0xFun 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented GF(2) Matrix PRNG Seed Recovery (0xFun 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- (BitStorm): PRNG using only XOR, shifts, and rotations is linear over GF(2).
- GF(2) Matrix PRNG Seed Recovery (0xFun 2026)

## Tools

python, numpy

## Phases

### analysis: Recognize GF(2) Matrix PRNG Seed Recovery (0xFun 2026)

(BitStorm): PRNG using only XOR, shifts, and rotations is linear over GF(2).

### exploitation: GF(2) Matrix PRNG Seed Recovery (0xFun 2026)

Apply the documented gf(2) matrix prng seed recovery (0xfun 2026) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np

def build_prng_matrix(prng_func, seed_bits=2048, output_bits=2048):
    """Build GF(2) matrix by running PRNG on unit vectors."""
    M = np.zeros((output_bits, seed_bits), dtype=np.uint8)
    for i in range(seed_bits):
        # Set bit i of seed
        seed = 1 > (output_bits - 1 - j)) & 1
    return M

# Given output, solve: M * seed = output (mod 2)
# Use GF(2) Gaussian elimination (see modern-ciphers.md solve_gf2)
seed = solve_gf2(M, output_bits_array)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#gf2-matrix-prng-seed-recovery-0xfun-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
