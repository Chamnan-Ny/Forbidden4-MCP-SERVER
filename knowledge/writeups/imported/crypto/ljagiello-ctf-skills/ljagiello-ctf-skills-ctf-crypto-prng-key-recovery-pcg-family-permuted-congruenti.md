# CTF Crypto - PRNG & Key Recovery - PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BC18C4EECBE19F1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#pcg-family-permuted-congruential-generator-xsh-rr-xsl-rr-dxsm
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

CTF uses PCG-64 (e.g., pcg64 from NumPy) or custom PCG-32 with small state. State update is LCG: s_{n+1} = a * s_n + c mod 2^k where k = 64 or 128. Output is a permuted slice: XSH-RR, XSL-RR, or the newer DXSM. PCG's output function hides bits but the LCG step is fully invertible.

## Concept

Apply the documented PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM) technique when a challenge shows the same pattern.

## Objective

Apply the documented PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/3 snippets parsed; none executed.

## Indicators

- CTF uses PCG-64 (e.g., pcg64 from NumPy) or custom PCG-32 with small state. State update is LCG: s_{n+1} = a * s_n + c mod 2^k where k = 64 or 128. Output is a permuted slice: XSH-
- PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM)

## Tools

python, z3, sage

## Phases

### analysis: Recognize PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM)

CTF uses PCG-64 (e.g., pcg64 from NumPy) or custom PCG-32 with small state. State update is LCG: s_{n+1} = a * s_n + c mod 2^k where k = 64 or 128. Output is a permuted slice: XSH-RR, XSL-RR, or the newer DXSM. PCG's output function hides bits but the LCG step is fully invertible.

### exploitation: PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM)

Apply the documented pcg family — permuted congruential generator (xsh-rr / xsl-rr / dxsm) technique with challenge-specific parameters and inspect the result.

```python
MASK128 = (1 > r) | (v 64 : rotate64(state ^ (state>>64), state>>122)"""
    xorshifted = (((state128 >> 64) ^ state128) >> 58) & MASK64  # upper bits for rotate not used here
    # canonical form per spec:
    rot = (state128 >> 122) & 63
    x = (state128 ^ (state128 >> 64)) & MASK64
    return rotr64(x, rot)

def pcg_step(state):
    return (state * MUL + INC) & MASK128

# Collect outputs, then reverse
outs = [...]  # observed 64-bit outputs
```

### analysis: PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM) (implementation 2)

Apply the documented pcg family — permuted congruential generator (xsh-rr / xsl-rr / dxsm) technique with challenge-specific parameters and inspect the result.

```python
def rotl64(v, r):
    r &= 63
    return ((v > (64 - r))) & MASK64

def invert_pcg_output(out, rot):
    """Given output `out` and guessed rot, recover the x = state ^ (state>>64) low 64."""
    return rotl64(out, rot)

# Full reversal: try all 64 rotations, solve LCG linkage with Z3
from z3 import BitVec, BitVecVal, Solver, LShR, RotateRight

def recover_pcg_z3(outputs):
    s = [BitVec(f's{i}', 128) for i in range(len(outputs)+1)]
    solver = Solver()
    for i in range(len(outputs)):
        solver.add(s[i+1] == s[i] * MUL + INC)  # mod 2^128 automatic for BitVec
        rot = LShR(s[i], 122)  # 6-bit rotate
        x = (s[i] ^ LShR(s[i], 64)) & 0xFFFFFFFFFFFFFFFF  # low 64 of xor
        # Z3 RotateRight expects concrete or symbolic rotation
        solver.add(RotateRight(x & 0xFFFFFFFFFFFFFFFF, rot) == outputs[i])
    # Alternative: branch instead of symbolic rotate for older Z3
    #   solver.add(Or(*[And(rot==r, RotateRight(x,r)==outputs[i]) for r in range(64)]))
    if solver.check().sat:
        m = solver.model()
        return [m[si].as_long() for si in s]
    return None
```

### analysis: PCG Family — Permuted Congruential Generator (XSH-RR / XSL-RR / DXSM) (implementation 3)

Apply the documented pcg family — permuted congruential generator (xsh-rr / xsl-rr / dxsm) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import *

# Sage brute-force over 64 rotations, then meet-in-the-middle on state
MUL = 25492914187169442445
INC = 1442695040888963407
MASK64 = (1> r) | (v > (64-rot))) & MASK64  # rotl
        # x = low64(state ^ (state>>64)); so high64(state) = low64(state) ^ x ^ carry from cross
        # Brute-force low64 via second output filter (still 2^64 worst; use Z3 in practice)
        # With 3 outputs, Sage's IntegerMod ring solves directly
        R = Zmod(2**128)
        # Encode as IntegerMod and let Sage solve — prefer Z3 path above for speed
        pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#pcg-family-permuted-congruential-generator-xsh-rr-xsl-rr-dxsm

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
