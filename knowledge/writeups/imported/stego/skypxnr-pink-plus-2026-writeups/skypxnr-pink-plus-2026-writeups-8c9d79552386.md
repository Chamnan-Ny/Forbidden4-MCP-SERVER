# Flashback

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4166946331A4C076`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: steganography/Flashback.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/steganography/Flashback.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

An old-school Macromedia Flash game (.swf) consisting of a multi-stage maze game.

## Concept

Extracting the 5 bitmasks and comparing them: The active 1-bits across all 5 levels are completely mutually exclusive (zero bit collisions between levels). Combining all 5 layers with a bitwise OR reconstructs a single unified 89 × 89 binary matrix.

## Objective

Reproduce the documented solution for Flashback and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import numpy as np

# Reconstructed 89x89 matrix from the combined 5 ActionScript layers
# grid = np.load("combined_89x89.npy")

# Unmasking QR with Mask Pattern 2
for r in range(89):
    for c in range(89):
        if c % 3 == 0:
            grid[r, c] ^= 1

# Extracting data bits and decoding Byte Mode stream
# Block 0 yielded 34 ASCII bytes:
# Decoded: <REDACTED_FLAG>
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `steganography/Flashback.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/steganography/Flashback.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
