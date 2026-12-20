# PoC Solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0D766016A99FE85`
> Repository: TCP1P/TCP1P-CTF-Special-Ramadhan-2025
> Original path: Crypto/Es Coco Prime/solver/PoC-Solver.md
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Es%20Coco%20Prime/solver/PoC-Solver.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** TCP 1 P CTF Special Ramadhan 2025
**Difficulty:** 

## Description

Pada tantangan ini peserta diberikan sebuah file output dari enkripsi "two modular coprime", singkatnya ini merupakan enkripsi "Euclidean Algoritm".

## Concept

Title : Es Coco Primer Type : Medium->Hard - Cryptography By @WanZKey

## Objective

Reproduce the documented solution for PoC Solver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution :

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution :

1. Verify Coprimality of a and b Confirm that gcd(32061, 25772) = 1 using the Euclidean Algorithm. Output: Confirmed coprime. 2. Apply Extended Euclidean Algorithm Find integers x and y such that: 32061x + 25772y = 1 Manual Calculation Steps: 32061 = 1*25772 + 6289 25772 = 4*6289 + 616 6289 = 10*616 + 129 616 = 4*129 + 100 129 = 1*100 + 29 100 = 3*29 + 13 29 = 2*13 + 3 13 = 4*3 + 1 Backward Substitution: 1 = 13 - 4*3 = 13 - 4*(29 - 2*13) = 9*13 - 4*29 = 9*(100 - 3*29) - 4*29 = 9*100 - 31*29 = 9*

**Expected:** Output: Confirmed coprime.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Ramadhan-2025`
- Path: `Crypto/Es Coco Prime/solver/PoC-Solver.md`
- Commit: `3f9c899e896c517ff981599e894aee0ce3a11d75`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Es%20Coco%20Prime/solver/PoC-Solver.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
