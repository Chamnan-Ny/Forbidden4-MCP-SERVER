# lf3r

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D79002B3AE448D13`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Crypto/lf3r/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/lf3r/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

LFSR's weakness comes from its linearity, so I come up with a new way to make it non-linear. Can you help me analyze it?

## Concept

LFSR's weakness comes from its linearity, so I come up with a new way to make it non-linear. Can you help me analyze it?

## Objective

Reproduce the documented solution for lf3r and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Denote the stream of lsb of state as a binary vector lfsr_lsb_stream, there is a matrix $M_2$ over $\mathbb{F}_2$ such that $\<REDACTED_FLAG> = \<REDACTED_FLAG> \cdot M_2$ can be derived from the MASK. Similarly, there is also another matrix $M_3$ over $\mathbb{F}_3$ that $\<REDACTED_FLAG> \cdot M_3 = \<REDACTED_FLAG>$. Solving this system over $\mathbb{F}_3$ results result in a 255-dimension affine space of solutions. (i.e. $\<REDACTED_FLAG> = \text{sol} +

**Expected:** output\_ternary\_digits}$.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Crypto/lf3r/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/lf3r/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
