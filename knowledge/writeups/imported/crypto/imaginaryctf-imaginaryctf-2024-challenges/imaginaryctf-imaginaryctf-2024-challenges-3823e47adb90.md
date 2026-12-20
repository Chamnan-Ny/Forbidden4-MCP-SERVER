# notitle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-232B1C3AE79DAC32`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Crypto/notitle/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/notitle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

The keys are obfuscated by a weird magic operation.

## Concept

The keys are obfuscated by a weird magic operation.

## Objective

Reproduce the documented solution for notitle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The magic_op computes the first kind of Chebyshev polynomials, and we can observe that either magic_op(x, p + 1) == 1 or magic_op(x, p - 1) == 1 for random x. This implies it corresponds to some group structure. First we have to obtain the h, which means it corresponds to some kind of discrete logarithm problem, and it is doable as p - 1 and p + 1 have a large smooth part. Either implementing Pohlig-Hellman algorithm yourself or find a homomorphism to GF(p^2) and call discrete_log would work. On

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Crypto/notitle/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/notitle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
