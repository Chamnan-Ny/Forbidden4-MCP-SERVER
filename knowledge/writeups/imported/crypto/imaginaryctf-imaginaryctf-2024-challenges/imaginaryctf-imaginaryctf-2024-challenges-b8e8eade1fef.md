# solitude

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-943634DA6377E4E9`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Crypto/solitude/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/solitude/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

The best thinking has been done in solitude. The worst has been done in turmoil. Thomas A. Edison

## Concept

The best thinking has been done in solitude. The worst has been done in turmoil. Thomas A. Edison

## Objective

Reproduce the documented solution for solitude and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat

## Phases

### exploitation: Solution

This RNG is a variant of https://en.wikipedia.org/wiki/Solitaire_(cipher), which is vulnerable as it tends to repeat keystream bytes. We can exploit this by XORing together consecutive bytes in different flag encryptions and selecting the most common combinations. This can be used to recover the flag. (see solve.py)

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Crypto/solitude/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Crypto/solitude/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
