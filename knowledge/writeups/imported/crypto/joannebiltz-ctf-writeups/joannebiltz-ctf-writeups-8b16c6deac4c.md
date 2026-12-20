# Missing and Missed (crypto, 273 solves, 300p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C94B839D42CF3D08`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_Pointer_Overflow/crypto_missing_and_missed/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crypto_missing_and_missed/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023 Pointer Overflow
**Difficulty:** 

## Description

We are given ciphertext to decode: [>+>+++>+++++++>++++++++++>>>++++++++++++.-.------------.+++++++++++++++++.--------------.+++++++++++++++++++++.------.++.----.---.-----------------.>+++++++++.>---------.++++++++++++++++++++++++.>---------.>---------------.>.+++++++.>++++++++.+++++++++++++++.

## Concept

We are given ciphertext to decode: [>+>+++>+++++++>++++++++++>>>++++++++++++.-.------------.+++++++++++++++++.--------------.+++++++++++++++++++++.------.++.----.---.-----------------.>+++++++++.>---------.++++++++++++++++++++++++.>---------.>---------------.>.+++++++.>++++++++.+++++++++++++++.

## Objective

Reproduce the documented solution for Missing and Missed (crypto, 273 solves, 300p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task analysis
- Solution

## Tools

dcode

## Phases

### analysis: Task analysis

We are given ciphertext to decode: [>+>+++>+++++++>++++++++++>>>++++++++++++.-.------------.+++++++++++++++++.--------------.+++++++++++++++++++++.------.++.----.---.-----------------.>+++++++++.>---------.++++++++++++++++++++++++.>---------.>---------------.>.+++++++.>++++++++.+++++++++++++++.

### exploitation: Solution

I recognize the ciphertext from a previous CTF as the BrainFuck language. Using dcode.fr we find our flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_Pointer_Overflow/crypto_missing_and_missed/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crypto_missing_and_missed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
