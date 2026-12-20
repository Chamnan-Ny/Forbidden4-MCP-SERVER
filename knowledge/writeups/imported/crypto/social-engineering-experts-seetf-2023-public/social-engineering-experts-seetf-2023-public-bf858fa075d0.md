# OpenEndedRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5213180D87485B89`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/OpenEndedRSA/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/OpenEndedRSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. s is odd. p and pp are primes, and p2 + pp2 == s 2. p is a 512 bit prime, so p must be odd 3. odd = odd + even as odd + odd = even, so pp2 must be even 4. This means pp must be even. By (1), pp must therefore be 2 5. We can then find p, and from there RSA decryption is trivial

## Concept

1. s is odd. p and pp are primes, and p2 + pp2 == s 2. p is a 512 bit prime, so p must be odd 3. odd = odd + even as odd + odd = even, so pp2 must be even 4. This means pp must be even. By (1), pp must therefore be 2 5. We can then find p, and from there RSA decryption is trivial

## Objective

Reproduce the documented solution for OpenEndedRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. s is odd. p and pp are primes, and p2 + pp2 == s 2. p is a 512 bit prime, so p must be odd 3. odd = odd + even as odd + odd = even, so pp2 must be even 4. This means pp must be even. By (1), pp must therefore be 2 5. We can then find p, and from there RSA decryption is trivial

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/OpenEndedRSA/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/OpenEndedRSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
