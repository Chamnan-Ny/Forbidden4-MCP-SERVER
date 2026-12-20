# Popcnt Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-858163860B856B49`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Popcnt Oracle/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This challenge reconstructs an RSA plaintext from an oracle that returns only its Hamming weight.

## Concept

The original server source exposes the bit count of an arbitrary ciphertext's decryption. The final solver preserves the established query strategy and public-key verification.

## Objective

Reproduce the documented solution for Popcnt Oracle and recover the flag.

## Prerequisites

- The original server source exposes the bit count of an arbitrary ciphertext's decryption. The final solver preserves the established query strategy and public-key verification.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

Multiplying the ciphertext by an encryption of a chosen value yields the Hamming weight of the correspondingly multiplied plaintext. Inverse halving and complement queries determine bits, while an additional multiple resolves equal-weight ambiguity.

**Expected:** Oracle: HW(m)
RSA transform: c' = c * a^e mod n -> HW(a*m mod n)
Bit recovery: inverse halving + complement query
Ambiguity recovery: query 3*m
Verification: pow(m, e, n) == c

### exploitation: Solution and Reproduction

../solve.py loads the TCP endpoint from ../instance.json, reconstructs the plaintext, verifies it with the public RSA equation, and submits it.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A bit can be inferred from the direction of the weight change.
- A separate multiple query for ties completes the recovery.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Popcnt Oracle/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Popcnt%20Oracle/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
