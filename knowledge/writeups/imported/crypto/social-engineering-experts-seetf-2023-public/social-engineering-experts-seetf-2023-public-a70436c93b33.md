# OpenEndedRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B35E44B3B9F7B83`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/BabyRC4/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/BabyRC4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. RC4 merely generates a stream of numbers to xor with a given plaintext 2. Since the key used in the RC4 (in Crypto.Cipher its referred to as ARC4) is constant in both enc() oracles, one can xor c1 and b'a'*36 to get the keystream used for the first 36 chars. 3. One then xors the keystream with c0, append the starting two letters to then obtain the flag.

## Concept

1. RC4 merely generates a stream of numbers to xor with a given plaintext 2. Since the key used in the RC4 (in Crypto.Cipher its referred to as ARC4) is constant in both enc() oracles, one can xor c1 and b'a'*36 to get the keystream used for the first 36 chars. 3. One then xors the keystream with c0, append the starting two letters to then obtain the flag.

## Objective

Reproduce the documented solution for OpenEndedRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. RC4 merely generates a stream of numbers to xor with a given plaintext 2. Since the key used in the RC4 (in Crypto.Cipher its referred to as ARC4) is constant in both enc() oracles, one can xor c1 and b'a'*36 to get the keystream used for the first 36 chars. 3. One then xors the keystream with c0, append the starting two letters to then obtain the flag.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/BabyRC4/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/BabyRC4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
