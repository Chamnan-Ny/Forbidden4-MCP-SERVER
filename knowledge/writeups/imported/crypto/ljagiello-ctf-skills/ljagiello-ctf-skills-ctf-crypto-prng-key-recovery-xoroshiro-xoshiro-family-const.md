# CTF Crypto - PRNG & Key Recovery - xoroshiro / xoshiro Family — Constants & Scramblers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B25DBFE8D6FC578E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#xoroshiro-xoshiro-family-constants-scramblers
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Non-cryptographic but CTF-predictable generators: xoroshiro128+, xoroshiro128, xoshiro256, xoshiro256++, and V8's xoroshiro128+ alias xs128p. Each has a distinct linear transition (xor/shift/rotate) and a scrambler that hides the state.

## Concept

Apply the documented xoroshiro / xoshiro Family — Constants & Scramblers technique when a challenge shows the same pattern.

## Objective

Apply the documented xoroshiro / xoshiro Family — Constants & Scramblers technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Non-cryptographic but CTF-predictable generators: xoroshiro128+, xoroshiro128, xoshiro256, xoshiro256++, and V8's xoroshiro128+ alias xs128p. Each has a distinct linear transition
- xoroshiro / xoshiro Family — Constants & Scramblers

## Tools

python, z3, sage

## Phases

### analysis: Recognize xoroshiro / xoshiro Family — Constants & Scramblers

Non-cryptographic but CTF-predictable generators: xoroshiro128+, xoroshiro128, xoshiro256, xoshiro256++, and V8's xoroshiro128+ alias xs128p. Each has a distinct linear transition (xor/shift/rotate) and a scrambler that hides the state.

### exploitation: xoroshiro / xoshiro Family — Constants & Scramblers

Apply the documented xoroshiro / xoshiro family — constants & scramblers technique with challenge-specific parameters and inspect the result.

```python
MASK64 = (1 > (64 - k))) & MASK64

def xoroshiro128_next(s0, s1, a=23, b=17, c=26):
    s1 ^= s0
    s0 = rotl64(s0, a) ^ s1 ^ ((s1 << b) & MASK64)
    s1 = rotl64(s1, c)
    return s0, s1

def xoshiro256_next(s):
    # s = [s0,s1,s2,s3]
    t = (s[1] << 17) & MASK64
    s[2] ^= s[0]
    s[3] ^= s[1]
    s[1] ^= s[2]
    s[0] ^= s[3]
    s[2] ^= t
    s[3] = rotl64(s[3], 45)
    return s

def scrambler_plus(s0, s1):            # xoroshiro128+
    return (s0 + s1) & MASK64

def scrambler_starstar(s0):             # xoroshiro128** / xoshiro256**
    return (rotl64((s0 * 5) & MASK64, 7) * 9) & MASK64
```

### analysis: xoroshiro / xoshiro Family — Constants & Scramblers (implementation 2)

Apply the documented xoroshiro / xoshiro family — constants & scramblers technique with challenge-specific parameters and inspect the result.

```python
from z3 import BitVec, BitVecVal, Solver, LShR, RotateLeft

def recover_xoroshiro128_plus(outputs):
    s0, s1 = BitVec('s0', 64), BitVec('s1', 64)
    solver = Solver()
    cur0, cur1 = s0, s1
    for o in outputs:
        solver.add((cur0 + cur1) == o)
        # step: s1 ^= s0; s0 = rotl(s0,23) ^ s1 ^ (s1<<17); s1 = rotl(s1,26)
        ns1 = cur1 ^ cur0
        ns0 = RotateLeft(cur0, 23) ^ ns1 ^ (ns1 << 17)
        ns1 = RotateLeft(ns1, 26)
        cur0, cur1 = ns0, ns1
    if solver.check().sat:
        m = solver.model()
        return m[s0].as_long(), m[s1].as_long()
    return None

def recover_xoshiro256_starstar(outputs):
    s = [BitVec(f's{i}', 64) for i in range(4)]
    solver = Solver()
    cur = s[:]
    for o in outputs:
        solver.add(RotateLeft((cur[0] * 5) & 0xFFFFFFFFFFFFFFFF, 7) * 9 == o)
        # xoshiro256 transition
        t = cur[1] << 17
        cur[2] ^= cur[0]
        cur[3] ^= cur[1]
        cur[1] ^= cur[2]
        cur[0] ^= cur[3]
        cur[2] ^= t
        cur[3] = RotateLeft(cur[3], 45)
        # loop continues with new cur
    if solver.check().sat:
        m = solver.model()
        return [m[si].as_long() for si in s]
    return None
```

### analysis: xoroshiro / xoshiro Family — Constants & Scramblers (implementation 3)

Apply the documented xoroshiro / xoshiro family — constants & scramblers technique with challenge-specific parameters and inspect the result.

```python
from sage.all import *

# Sage: model xoroshiro as linear system over GF(2) plus scrambler as integer constraints
# For xoroshiro128+, brute-force via Sage's BitVector SAT or convert to z3 via sage's z3 interface
# Prefer pure-Python Z3 path above; Sage path mirrors it with sage's z3 solver bridge
def sage_xoroshiro(outputs):
    from sage.sat.boolean_polynomials import solve as sat_solve
    # Encode transition as Boolean polynomials, scrambler as carry constraints
    pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#xoroshiro-xoshiro-family-constants-scramblers

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
