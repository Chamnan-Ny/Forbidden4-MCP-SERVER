# sparse exception solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2545B26CD1CBA7B4`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Reduce, Reuse, Recycle/output/support/sparse_exception_solver.py
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/sparse_exception_solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Fast candidate recovery using the sparse 8/9 positions of hex ASCII.

For the five-bit (q0..q3, alpha) representation used by the tag equations,
q3 is one only for the hexadecimal symbols 8 and 9.  A random 32-nibble key
therefore has only four such positions on average.  Guessing those positions
turns 32 dense domain constraints into linear equations and leaves a tiny
affine space to check.

## Concept

Fast candidate recovery using the sparse 8/9 positions of hex ASCII.

For the five-bit (q0..q3, alpha) representation used by the tag equations,
q3 is one only for the hexadecimal symbols 8 and 9.  A random 32-nibble key
therefore has only four such positions on average.  Guessing those positions
turns 32 dense domain constraints into linear equations and leaves a tiny
affine space to check.

## Objective

Use the documented sparse exception solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sparse exception solver
- crypto
- Python

## Tools

python, pycryptodome

## Phases

### analysis: Review the documented script

Fast candidate recovery using the sparse 8/9 positions of hex ASCII.

For the five-bit (q0..q3, alpha) representation used by the tag equations,
q3 is one only for the hexadecimal symbols 8 and 9.  A random 32-nibble key
therefore has only four such positions on average.  Guessing those positions
turns 32 dense domain constraints into linear equations and leaves a tiny
affine space to check.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sparse exception solver

Run the documented sparse exception solver script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Fast candidate recovery using the sparse 8/9 positions of hex ASCII.

For the five-bit (q0..q3, alpha) representation used by the tag equations,
q3 is one only for the hexadecimal symbols 8 and 9.  A random 32-nibble key
therefore has only four such positions on average.  Guessing those positions
turns 32 dense domain constraints into linear equations and leaves a tiny
affine space to check.
"""

from __future__ import annotations

import itertools
import json
import sys
import time
from pathlib import Path

from Crypto.Cipher import AES

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import enumerate_key_candidates as enum
import experimental_sat_solver as rrr

VALID = frozenset(range(10)) | frozenset(range(17, 23))

def parity(value: int) -> int:
    return value.bit_count() & 1

def affine_solutions(rows: list[tuple[int, int]], variables: int) -> tuple[int, list[int]] | None:
    """Return one solution and a nullspace basis for parity(mask & x) == rhs."""
    packed = [mask | ((rhs & 1) > variables) & 1) for row in packed):
        return None
    solution = 0
    for column, index in pivot_rows.items():
        if (packed[index] >> variables) & 1:
            solution |= 1 > (5 * char + 3)) & 1) > (5 * char + 3)) & 1)  int:
        assignment = solution
        while selector_value:
            bit = (selector_value & -selector_value).bit_length() - 1
            assignment ^= kernel[bit]
            selector_value &= selector_value - 1
        return assignment

    base_assignment = lift(zero_selectors)
    response_assignments = [lift(zero_selectors ^ response) ^ base_assignment for response in responses]
    free_assignments = [lift(zero_selectors ^ vector) ^ base_assignment for vector in q_kernel]
    return base_assignment, response_assignments, free_assignments

def candidate_key(assignment: int) -> bytes | None:
    nibbles = []
    for char in range(32):
        encoded = (assignment >> (5 * char)) & 31
        if encoded not in VALID:
            return None
        q = encoded & 15
        alpha = encoded >> 4
        nibbles.append(q if alpha == 0 else q + 9)
    return bytes((nibbles[i] > bit) & 1) > bit) & 1))
            reduced = affine_solutions(rows, 16)
            if reduced is None:
                continue
            free_solution, remaining = reduced
            assignment0 = assignment_base
            for index, vector in enumerate(free_vectors):
                if free_solution & (1  None:
    data = json.loads((HERE / "reduced-selftest.json").read_text())
    key, stats = recover_from_reduced(
        int(data["solution"], 16),
        [int(item, 16) for item in data["kernel"]],
        bytes.fromhex(data["H"]),
    )
    expected = bytes.fromhex(data["expected_key"])
    if key != expected:
        raise AssertionError(f"wrong key: {key.hex()} != {expected.hex()}")
    print(f"FOUND {key.hex()} {stats}")

if __name__ == "__main__":
    self_test()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Reduce, Reuse, Recycle/output/support/sparse_exception_solver.py`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/sparse_exception_solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
