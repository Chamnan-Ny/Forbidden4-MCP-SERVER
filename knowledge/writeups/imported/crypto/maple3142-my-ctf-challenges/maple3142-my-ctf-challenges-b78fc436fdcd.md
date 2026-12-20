# Collision

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E16FF18800AF5C3E`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Collision/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Collision/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

All you need is to find a hash collision for this, pretty simple right?

## Concept

All you need is to find a hash collision for this, pretty simple right?

## Objective

Reproduce the documented solution for Collision and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

First, CPython's SipHash-1-3 is a keyed hash function, which is seeded by PYTHONHASHSEED if present. From here, we know that it use PYTHONHASHSEED as an initial state to a LCG with modulus $2^{32}$, and extract 23..16 bits to generate key bytes. Apparently, only the lower 24 bits of PYTHONHASHSEED matters. We can verify this by: What this implies is that can we can brute-force the lower 24 bits of PYTHONHASHSEED to compute the hash of given prefix, then do an inverse lookup to find the key. Impl

```python
> python -c 'print(567 + 2**24)'
16777783

> PYTHONHASHSEED=567 python -c 'print(hash(b"a"))'
3702142049416087210

> PYTHONHASHSEED=16777783 python -c 'print(hash(b"a"))'
3702142049416087210
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Collision/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Collision/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
