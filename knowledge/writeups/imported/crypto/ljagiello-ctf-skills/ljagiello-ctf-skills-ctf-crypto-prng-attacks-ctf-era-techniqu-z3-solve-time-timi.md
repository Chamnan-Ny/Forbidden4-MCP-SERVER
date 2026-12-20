# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E26C6FD2E7CE61DE`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#z3-solve-time-timing-oracle-on-prng-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Cannot directly check a PRNG guess, but Solver.check() takes measurably longer for correct inputs because the constraint graph becomes UNSAT-hard instead of trivially SAT. Brute-force each character by timing Z3 with a tight timeout.

## Concept

Apply the documented Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Cannot directly check a PRNG guess, but Solver.check() takes measurably longer for correct inputs because the constraint graph becomes UNSAT-hard instead of trivially SAT. Brute-fo
- Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018)

## Tools

python, z3

## Phases

### analysis: Recognize Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018)

Cannot directly check a PRNG guess, but Solver.check() takes measurably longer for correct inputs because the constraint graph becomes UNSAT-hard instead of trivially SAT. Brute-force each character by timing Z3 with a tight timeout.

### exploitation: Z3 Solve-Time Timing Oracle on PRNG (X-MAS CTF 2018)

Apply the documented z3 solve-time timing oracle on prng (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from z3 import Solver, sat
for c in string.printable:
    s = Solver()
    s.set('timeout', 500)
    s.add(prng_constraints(flag + c, ciphertext))
    t = time.time()
    if s.check() == sat and (time.time() - t) > 0.4:
        flag += c
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#z3-solve-time-timing-oracle-on-prng-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
