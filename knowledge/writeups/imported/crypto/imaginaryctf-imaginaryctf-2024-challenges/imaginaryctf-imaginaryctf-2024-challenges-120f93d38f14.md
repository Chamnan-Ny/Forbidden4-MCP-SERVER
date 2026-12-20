# coast

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EABE4C91F4BC0E88`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Crypto/coast/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/coast/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

Isogeny cryptography seems so fun, so I build a new cryptosystem based on CSIDH.

## Concept

Isogeny cryptography seems so fun, so I build a new cryptosystem based on CSIDH.

## Objective

Reproduce the documented solution for coast and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sage

## Phases

### exploitation: Solution

First, due to how the group action is implemented the sign of es in private key does not matter. Second, the order of the auxiliary point G leaks the degree of isogeny. (i.e.g G has order p+1 but becomes (p+1)//3 after a 3-isogeny) So computing the order of G in public key reveals the secret isogeny, and we can compute the shared secret to decrypt the flag. See solve.sage for details.

**Expected:** reveals the secret isogeny, and we can compute the shared secret to decrypt the flag.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Crypto/coast/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/coast/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
