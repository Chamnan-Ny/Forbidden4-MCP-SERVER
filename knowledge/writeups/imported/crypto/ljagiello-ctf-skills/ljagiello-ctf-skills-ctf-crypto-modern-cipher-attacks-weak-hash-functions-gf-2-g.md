# CTF Crypto - Modern Cipher Attacks - Weak Hash Functions / GF(2) Gaussian Elimination

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0377871B2B569EBB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#weak-hash-functions-gf2-gaussian-elimination
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Linear permutations (only XOR, rotations) are algebraically attackable. Build transformation matrix and solve over GF(2).

## Concept

Apply the documented Weak Hash Functions / GF(2) Gaussian Elimination technique when a challenge shows the same pattern.

## Objective

Apply the documented Weak Hash Functions / GF(2) Gaussian Elimination technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Linear permutations (only XOR, rotations) are algebraically attackable. Build transformation matrix and solve over GF(2).
- Weak Hash Functions / GF(2) Gaussian Elimination

## Tools

python, numpy

## Phases

### analysis: Recognize Weak Hash Functions / GF(2) Gaussian Elimination

Linear permutations (only XOR, rotations) are algebraically attackable. Build transformation matrix and solve over GF(2).

### exploitation: Weak Hash Functions / GF(2) Gaussian Elimination

Apply the documented weak hash functions / gf(2) gaussian elimination technique with challenge-specific parameters and inspect the result.

```python
import numpy as np

def solve_gf2(A, b):
    """Solve Ax = b over GF(2)."""
    m, n = A.shape
    Aug = np.hstack([A, b.reshape(-1, 1)]) % 2
    pivot_cols, row = [], 0
    for col in range(n):
        pivot = next((r for r in range(row, m) if Aug[r, col]), None)
        if pivot is None: continue
        Aug[[row, pivot]] = Aug[[pivot, row]]
        for r in range(m):
            if r != row and Aug[r, col]: Aug[r] = (Aug[r] + Aug[row]) % 2
        pivot_cols.append((row, col)); row += 1
    if any(Aug[r, -1] for r in range(row, m)): return None
    x = np.zeros(n, dtype=np.uint8)
    for r, c in reversed(pivot_cols):
        x[c] = Aug[r, -1] ^ sum(Aug[r, c2] * x[c2] for c2 in range(c+1, n)) % 2
    return x
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#weak-hash-functions-gf2-gaussian-elimination

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
