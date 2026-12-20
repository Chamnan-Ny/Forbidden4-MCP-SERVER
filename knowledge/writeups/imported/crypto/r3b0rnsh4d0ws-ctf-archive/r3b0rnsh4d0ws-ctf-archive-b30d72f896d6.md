# BroncoCTF 2026 - Grandma's Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FC84A73842B273AC`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/BroncoCTF-2026/Crypto/broncoctf2026_grandmas_secret.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/BroncoCTF-2026/Crypto/broncoctf2026_grandmas_secret.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

Grandma left you a secret message in her recipe book. Can you figure out what it says? Ciphertext: GVXX FVXV AFXF XVGA DAFF Key: SUGAR Grid from Letter.jpeg (6x6 ADFGVX grid)

## Concept

Grandma left you a secret message in her recipe book. Can you figure out what it says? Ciphertext: GVXX FVXV AFXF XVGA DAFF Key: SUGAR Grid from Letter.jpeg (6x6 ADFGVX grid)

## Objective

Reproduce the documented solution for BroncoCTF 2026 - Grandma's Secret and recover the flag.

## Prerequisites

- Custom Python solver (solve.py, solve2.py, solve3.py) Manual verification of grid coordinates

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Grid Reconstruction
- Solution
- Solution Code

## Tools

python

## Phases

### recon: Grid Reconstruction

From the provided Letter.jpeg image, we reconstruct the 6x6 Polybius square:

Documented artifact:
A  D  F  G  V  X
  A | B  3  M  R  L  I
  D | A  6  F  O  8  2
  F | C  7  S  E  U  H
  G | Z  9  D  X  K  V
  V | 1  Q  Y  W  5  P
  X | N  J  T  4  G  O

### exploitation: Solution

Running the provided solver script yields: The decrypted plaintext is JELLYDONUT, giving the flag <REDACTED_FLAG>.

Documented artifact:
After undoing transposition: XDFGAVAVVFGFXXXAFVXF
Flag: JELLYDONUT
BroncoCTF flag: <REDACTED_FLAG>

### exploitation: Solution Code

The provided solve.py correctly implements the ADFGVX decryption:

```python
#!/usr/bin/env python3
"""
Grandma's Secret - ADFGVX Cipher Solver
Ciphertext: GVXX FVXV AFXF XVGA DAFF
Key: SUGAR
Grid from image:
     A  D  F  G  V  X
  A | B  3  M  R  L  I
  D | A  6  F  O  8  2
  F | C  7  S  E  U  H
  G | Z  9  D  X  K  V
  V | 1  Q  Y  W  5  P
  X | N  J  T  4  G  O
"""

ciphertext = "GVXXFVXVAFXFXVGADAFF"
key = "SUGAR"

# ... ADFGVX decryption implementation ...
```

## Lessons Learned

- ADFGVX is a two-step cipher: First a Polybius square substitution, then columnar transposition 2.
- Order matters: Must undo transposition FIRST, then substitution 3.
- Key scheduling: Columnar transposition key order is determined by alphabetical sorting of the key letters 4.
- Grid reconstruction: Critical to accurately extract the 6x6 grid from the image

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/BroncoCTF-2026/Crypto/broncoctf2026_grandmas_secret.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/BroncoCTF-2026/Crypto/broncoctf2026_grandmas_secret.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
