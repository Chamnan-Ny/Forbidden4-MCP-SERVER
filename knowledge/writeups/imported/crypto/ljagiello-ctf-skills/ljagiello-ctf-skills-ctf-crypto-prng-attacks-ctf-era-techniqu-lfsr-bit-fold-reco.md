# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D81E8175438B817`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#lfsr-bit-fold-recovery-from-ascii-parity-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Custom PRNG XORs shifts of a 32-bit state into an 8-bit output byte. Observed bytes are ASCII (top bit = 0), so each observed byte leaks one parity bit of the internal state. Combine enough parity constraints via Gaussian elimination over GF(2) to recover state without brute force.

## Concept

Apply the documented LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Custom PRNG XORs shifts of a 32-bit state into an 8-bit output byte. Observed bytes are ASCII (top bit = 0), so each observed byte leaks one parity bit of the internal state. Combi
- LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018)

## Tools

python, numpy

## Phases

### analysis: Recognize LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018)

Custom PRNG XORs shifts of a 32-bit state into an 8-bit output byte. Observed bytes are ASCII (top bit = 0), so each observed byte leaks one parity bit of the internal state. Combine enough parity constraints via Gaussian elimination over GF(2) to recover state without brute force.

### exploitation: LFSR Bit-Fold Recovery from ASCII Parity (X-MAS CTF 2018)

Apply the documented lfsr bit-fold recovery from ascii parity (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
# Collect parity constraints: each observed ASCII byte gives top_bit == 0
# Each bit of each byte is a linear combination of state bits
# Stack rows, solve in GF(2)
import numpy as np
A = np.array(constraint_rows, dtype=np.uint8)
b = np.array(known_bits,      dtype=np.uint8)
state = gf2_solve(A, b)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#lfsr-bit-fold-recovery-from-ascii-parity-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
