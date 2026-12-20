# Unquestioned and Unrestrained (crypto, 327 solves, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-069D44CC15ED3523`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_Pointer_Overflow/crypto_unquestioned_and_unrestrained/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crypto_unquestioned_and_unrestrained/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023 Pointer Overflow
**Difficulty:** 

## Description

We are given ciphertext to decode: cG9jdGZ7dXdzcF80MTFfeTB1Ml84NDUzXzQyM184MzEwbjlfNzBfdTV9

## Concept

We are given ciphertext to decode: cG9jdGZ7dXdzcF80MTFfeTB1Ml84NDUzXzQyM184MzEwbjlfNzBfdTV9

## Objective

Reproduce the documented solution for Unquestioned and Unrestrained (crypto, 327 solves, 100p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task analysis
- Solution

## Tools

cyberchef

## Phases

### analysis: Task analysis

We are given ciphertext to decode: cG9jdGZ7dXdzcF80MTFfeTB1Ml84NDUzXzQyM184MzEwbjlfNzBfdTV9

### exploitation: Solution

The ciphertext looks like base64. We put it into Cyberchef Online and find our flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_Pointer_Overflow/crypto_unquestioned_and_unrestrained/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crypto_unquestioned_and_unrestrained/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
