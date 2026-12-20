# babyring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B7584ADCAB3B95A`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/0CTF-quals/babyring/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/0CTF-quals/babyring/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2020
**Difficulty:** 

## Description

babyring ======== Let's treat the ciphertexts as random numbers: C1, C2, ..., C64 Since RC4 is just XOR, we can extract a list of RC4 keys for each round. So the constraint we have to satisfy is: Combining all the RC4 keys together, we get So we have to find a set of ciphertexts that xor to a given value. To solve this, we generate 64 random plaintexts and their ciphertexts, do gaussian elimination on them to find the subset which xors to the given value. If we find such a subset, for the ones that are picked we send that plaintext, and the ones that are not picked, we send 0, since pow(0, e, N) == 0. It may take a few tries before we find a invertible matrix.

## Concept

babyring ======== Let's treat the ciphertexts as random numbers: C1, C2, ..., C64 Since RC4 is just XOR, we can extract a list of RC4 keys for each round. So the constraint we have to satisfy is: Combining all the RC4 keys together, we get So we have to find a set of ciphertexts that xor to a given value. To solve this, we generate 64 random plaintexts and their ciphertexts, do gaussian elimination on them to find the subset which xors to the given value. If we find such a subset, for the ones that are picked we send that plaintext, and the ones that are not picked, we send 0, since pow(0, e, N) == 0. It may take a few tries before we find a invertible matrix.

## Objective

Reproduce the documented solution for babyring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
v ^ C1 ^ RC4_1 ^ C2 ^ RC4_2 ^ ... ^ C64 ^ RC4_64 == v

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
C1 ^ C2 ^ ... ^ C64 == RC4

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/0CTF-quals/babyring/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/0CTF-quals/babyring/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
