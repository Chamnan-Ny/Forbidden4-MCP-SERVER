# ECLCG

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2610C51D3D151F8`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/ECLCG/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/ECLCG/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

LCG is fun, ECDSA is fun too, so why not combine them together?

## Concept

LCG is fun, ECDSA is fun too, so why not combine them together?

## Objective

Reproduce the documented solution for ECLCG and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution by @lance_roy from Kalmarunionen

## Tools

python, sage

## Phases

### exploitation: Solution

Warning: I do not fully understand why my solver works, so the explanation here is most likely wrong. This writeup will roughly explain how solve2.py work, which is modified from my first working solver solve.py. But what they actually do is the same, just with different implementation. First, take any two message and signature pairs $(z_1, r_1, s_1)$ and $(z_2, r_2, s_2)$, we can derive the following equation from ECDSA signing process: $$ s_1^{-1} z_1 - s_2^{-1} z_2 + (s_1^{-1} r_1 - s_2^{-1}

### exploitation: Solution by @lance_roy from Kalmarunionen

His idea is to recover a and p using a variant of Stern's attack, then it becomes a similar problem to my old challenge Easy DSA:LCG (or "Pseudo-Random" Number Generation within Cryptographic Algorithms: the DSS Case). Lance Roy: Stern's attack is usually done when you are given the high bits of the LCG output, but it works equally well with the low bits of the LCG output, or more generally reducing the LCG output modulo a second, smaller modulus. Lance Roy: Because I didn't get the LCG output e

**Expected:** output, but it works equally well with the low bits of the LCG output, or more generally reducing the LCG output modulo a second, smaller modulus.

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/ECLCG/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/ECLCG/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
