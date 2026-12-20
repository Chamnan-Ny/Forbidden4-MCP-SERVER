# Mini RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6CA4AC99658BDF2`
> Repository: patorsiang/ctf-writeups
> Original path: practice/picogym/mini-rsa/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/picogym/mini-rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoGym (picoCTF 2021)
**Difficulty:** 

## Description

What happens if you have a small exponent? There is a twist though, we padded the plaintext so that (M e) is just barely larger than N. Let's decrypt this. values.txt provides a ~3000-bit N, e = 3, and a ciphertext c. No private key, no server — just those three numbers.

## Concept

What happens if you have a small exponent? There is a twist though, we padded the plaintext so that (M e) is just barely larger than N. Let's decrypt this. values.txt provides a ~3000-bit N, e = 3, and a ciphertext c. No private key, no server — just those three numbers.

## Objective

Reproduce the documented solution for Mini RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Walkthrough
- Exploit / Script

## Tools

python

## Phases

### exploitation: Solution Walkthrough

1. Parse N and c out of values.txt; e = 3 is given directly. 2. Try k = 0, 1, 2, ...: for each, compute target = c + k*N and take its integer cube root via binary search (no external big-int math library needed — Python's arbitrary-precision int is enough). 3. Stop at the first k where root3 == target exactly — that root is M. Here that's k = 0. 4. Convert M back to bytes; the decoded plaintext is left-padded with literal space characters (0x20), not null bytes — strip and read off the flag.

### exploitation: Exploit / Script

solve.py — python3 solve.py, standard library only. test_recon.py — 4 tests: 1 correctness against the real values.txt, 1 characterisation (confirms k=0 rather than assuming the blurb's k=1 framing), 1 known-bad case for the root finder, 1 synthetic round-trip that forces k=2 — since the real capture only ever exercises the k=0 branch, this is the only thing that actually tests the search loop.

## Lessons Learned

- A small e is the entire vulnerability once there's no padding
- Verify the challenge's own framing instead of coding to it
- Watch for padding that isn't null bytes. The recovered plaintext
- Test the part of the algorithm the real data doesn't exercise. The

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `practice/picogym/mini-rsa/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/practice/picogym/mini-rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
