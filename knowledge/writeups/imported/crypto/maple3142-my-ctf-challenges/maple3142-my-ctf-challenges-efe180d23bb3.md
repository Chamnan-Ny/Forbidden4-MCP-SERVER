# BrokenShare

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13BF27BCA61F0488`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/BrokenShare/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/BrokenShare/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

I implemented another secret sharing this year, but it doesn’t recover the flag correctly. Can you help me fix it and recover the flag?

## Concept

I implemented another secret sharing this year, but it doesn’t recover the flag correctly. Can you help me fix it and recover the flag?

## Objective

Reproduce the documented solution for BrokenShare and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Since numpy use 64-bit signed integer by default, the $f(x)$ actually computes: $$ f(x)=\left( \left( \sum_{i=0}^{t-1} a_i x^i \right) \<REDACTED_FLAG>}{M} \right) \mod{p} $$ where $a_i$ are the polynomial coefficients, $M=2^{64}$ and bmod denotes *balanced modulo* operation. (modulo $M$ and subtract $M$ if the result is greater than $M/2$) For each share $(x_j,y_j)$, we can write down an equation: $$ y_j = \left( \sum_{i=0}^{t-1} a_i x_j^i \right) - t_j M - k_j p $$ Notice that the result of

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/BrokenShare/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/BrokenShare/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
