# Hokan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B433481E2090856`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Hokan/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** easy

## Description

This cryptography challenge recovers exponents, coefficient relations, and the modulus from a sparse-polynomial evaluation oracle.

## Concept

The supplied archive and Sage source establish the input bounds and term-count constraints. The final automation path was checked against the original query record and recovery script.

## Objective

Reproduce the documented solution for Hokan and recover the flag.

## Prerequisites

- The supplied archive and Sage source establish the input bounds and term-count constraints. The final automation path was checked against the original query record and recovery script.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file, sage

## Phases

### analysis: Core Analysis

Lattice reduction finds small integer relations among evaluations at fixed points. Those relations recover monomial exponents and coefficient ratios, after which the GCD of minors determines the hidden modulus.

**Expected:** Artifact: hokan.tar.gz
Model: sparse polynomial over 11 variables, total degree  exponent vectors -> coefficient ratios -> GCD of minors -> modulus

### exploitation: Solution and Reproduction

../solve.py reads the TCP endpoint from ../instance.json and performs querying, recovery, and answer submission in one run. Only the instance file needs updating for a replacement service.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The useful information lies in integer relations among evaluations rather than in isolated values.
- Deriving the modulus from those relations made the solution stable.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Hokan/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Hokan/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
