# Hokan -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-424C22973D787CFE`
> Repository: secopssite/BHMEA26
> Original path: crypto/hokan.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/hokan.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** medium

## Description

The secret is a sparse multivariate polynomial (11 variables, total degree ≤ 11, only 5 non-zero terms) with an unknown modulus, and you only get 8 oracle evaluations. LLL finds small integer relations among the evaluations; those relations recover the monomial exponent vectors and coefficient ratios, and the GCD of minors of the evaluation matrix pins the hidden modulus.

## Concept

Lattice reduction on a matrix built from the 8 evaluations yields short integer relations. Those relations determine which monomials are present (their exponent vectors) and the ratios between their coefficients; taking the GCD of the minors of the sample matrix recovers the modulus that everything is reduced under. With the modulus and terms known, solve for the coefficients → the polynomial encodes the flag.

## Objective

Reproduce the documented solution for Hokan -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip sagemath; pip3 install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution

## Tools

netcat, python, pwntools, sage

## Phases

### analysis: Analysis

Lattice reduction on a matrix built from the 8 evaluations yields short integer relations. Those relations determine which monomials are present (their exponent vectors) and the ratios between their coefficients; taking the GCD of the minors of the sample matrix recovers the modulus that everything is reduced under. With the modulus and terms known, solve for the coefficients → the polynomial encodes the flag.

**Expected:** Model    : sparse polynomial over 11 variables, total degree  exponent vectors -> coefficient ratios -> GCD of minors -> modulus

### exploitation: Solution

1. Query the oracle at 8 chosen points (small fixed vectors work). 2. Build the evaluation matrix; run LLL to get small integer relations → the 5 monomial exponent vectors and coefficient ratios. 3. Compute the GCD of the minors to recover the modulus. 4. Solve the resulting linear system for the coefficients → reconstruct the polynomial → decode the flag.

```bash
sage solve.sage      # LLL relation-finding + GCD-of-minors modulus recovery
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `crypto/hokan.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/hokan.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
