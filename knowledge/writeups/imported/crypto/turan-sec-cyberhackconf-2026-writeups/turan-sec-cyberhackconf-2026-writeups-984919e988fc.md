# Bugun

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D331483F27C4F17A`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: crypto/bugun/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/bugun/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

You are given 3 plaintext-ciphertext pairs and a 4th ciphertext to decrypt. Find the pattern and recover the plaintext. Files: src/crypto.txt

## Concept

You are given 3 plaintext-ciphertext pairs and a 4th ciphertext to decrypt. Find the pattern and recover the plaintext. Files: src/crypto.txt

## Objective

Reproduce the documented solution for Bugun and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The ciphertext uses an arithmetic progression shift cipher — a variation of Caesar where each character is shifted by a different amount following an arithmetic sequence. Pattern analysis from the 3 examples: Key insight: The step between shift increments decreases by 1 each example (4→3→2), so the 4th ciphertext uses step +1 (i.e., shifts +1, +2, +3, +4, ...). Numbers shift by their positional value too (e.g., 72 at position 14 shifts by 53 forward → 19). The plaintext meaning confirms the patt

Documented artifact:
g → f  (shift 1)
5 → 3  (position 2, numeric shift)
y → v  (shift 3)
v → r  (shift 4)
...

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `crypto/bugun/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/bugun/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
