# CTF Reverse - Competition-Specific Patterns (Part 3) - x86 16-bit MBR psadbw Constraint Solving (CSAW 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3690FEC7E6E14899`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#x86-16-bit-mbr-psadbw-constraint-solving-csaw-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Bootable MBR uses SSE2 psadbw (Packed Sum of Absolute Differences of Bytes) on xmm registers to validate the flag. Each iteration masks 2 input bytes, computes psadbw against known constants, and compares the sum to an expected value.

## Concept

Apply the documented x86 16-bit MBR psadbw Constraint Solving (CSAW 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented x86 16-bit MBR psadbw Constraint Solving (CSAW 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Bootable MBR uses SSE2 psadbw (Packed Sum of Absolute Differences of Bytes) on xmm registers to validate the flag. Each iteration masks 2 input bytes, computes psadbw against known
- x86 16-bit MBR psadbw Constraint Solving (CSAW 2017)

## Tools

python, numpy

## Phases

### analysis: Recognize x86 16-bit MBR psadbw Constraint Solving (CSAW 2017)

Bootable MBR uses SSE2 psadbw (Packed Sum of Absolute Differences of Bytes) on xmm registers to validate the flag. Each iteration masks 2 input bytes, computes psadbw against known constants, and compares the sum to an expected value.

### exploitation: x86 16-bit MBR psadbw Constraint Solving (CSAW 2017)

Apply the documented x86 16-bit mbr psadbw constraint solving (csaw 2017) technique with challenge-specific parameters and inspect the result.

```asm
psadbw xmm0, xmm1
; For each of 8 byte pairs: sum += |xmm0[i] - xmm1[i]|
; Result stored as 16-bit integer in low qword of xmm0
```

### analysis: x86 16-bit MBR psadbw Constraint Solving (CSAW 2017) (implementation 2)

Apply the documented x86 16-bit mbr psadbw constraint solving (csaw 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** |a[0] - k[0]| + |a[1] - k[1]| + ... + |a[7] - k[7]| = C

### analysis: x86 16-bit MBR psadbw Constraint Solving (CSAW 2017) (implementation 3)

Apply the documented x86 16-bit mbr psadbw constraint solving (csaw 2017) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np
from itertools import product

# For each 2-byte masked group, extract the constants and expected sum
# Equations are not purely linear (absolute value), but printable ASCII
# constrains each byte to [0x20, 0x7e], limiting brute-force space

def solve_psadbw_group(known_constants, expected_sum, printable_range=(0x20, 0x7e)):
    """Brute-force 2 unknown bytes given sum-of-abs-diff constraint."""
    solutions = []
    for a, b in product(range(*printable_range), repeat=2):
        pair = [a, b]
        sad = sum(abs(pair[i] - known_constants[i]) for i in range(len(pair)))
        if sad == expected_sum:
            solutions.append(bytes([a, b]))
    return solutions

# For ambiguous cases with multiple solutions: apply additional constraints
# (flag format prefix, character frequency, subsequent iterations)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#x86-16-bit-mbr-psadbw-constraint-solving-csaw-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
