# Reduce, Reuse, Recycle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6756B9302920A45`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Reduce, Reuse, Recycle/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This challenge combines AES-GCM key-and-nonce reuse with partial tag disclosure to recover the required key material.

## Concept

The original service alternates between two keys, reuses one nonce, and reveals alternating tag nibbles. The established finite-field equations and length-selection strategy were consolidated into one execution path.

## Objective

Reproduce the documented solution for Reduce, Reuse, Recycle and recover the flag.

## Prerequisites

- The original service alternates between two keys, reuses one nonce, and reveals alternating tag nibbles. The established finite-field equations and length-selection strategy were consolidated into one execution path.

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

Chosen plaintext lengths constrain the unknowns in the GHASH equations and recover the first key's hash subkey. Reconstructed full tags then provide the value needed for the nonce query handled by the second key.

**Expected:** Primitive: AES-GCM
Fault: identical nonce reused across alternating keys
Leak: alternating authentication-tag nibbles
Chosen UTF-8 lengths: 47, 48, 49, 50
Recovery: GF(2) equations -> GHASH H -> full tags -> nonce value

### exploitation: Solution and Reproduction

../solve.py uses the TCP endpoint from ../instance.json. The default path is the established remote solution, with self-testing retained as a separate option.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- Partial tags become sufficient once nonce reuse links the equations.
- Adjusting input lengths to simplify the GHASH structure is the key step.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Reduce, Reuse, Recycle/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
