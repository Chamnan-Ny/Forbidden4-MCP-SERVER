# MAT247 — Write up (194 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB2EA34CC04F7836`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Crypto/MAT247/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/MAT247/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** UofTCTF
**Difficulty:** 

## Description

You’re given: chall.py (generator) and output.txt (the “ciphertext”). A prime field GF(p) and a fixed 12×12 matrix A over GF(p). The generator converts the flag to bits and prints one 12×12 matrix per bit: If the bit is 0, it prints gen_commuting_matrix(A) (some matrix S such that SA = AS). If the bit is 1, it prints a random power A^k. So output.txt is a sequence of 368 matrices, each encoding one flag bit.

## Concept

You’re given: chall.py (generator) and output.txt (the “ciphertext”). A prime field GF(p) and a fixed 12×12 matrix A over GF(p). The generator converts the flag to bits and prints one 12×12 matrix per bit: If the bit is 0, it prints gen_commuting_matrix(A) (some matrix S such that SA = AS). If the bit is 1, it prints a random power A^k. So output.txt is a sequence of 368 matrices, each encoding one flag bit.

## Objective

Reproduce the documented solution for MAT247 — Write up (194 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 8) Solver (reproducible)

## Tools

python

## Phases

### exploitation: 8) Solver (reproducible)

Run:

```bash
python3 solve.py
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Crypto/MAT247/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Crypto/MAT247/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
