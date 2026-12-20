# flagtor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-001A8B5835F5E350`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/flagtor/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/flagtor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

I threw in a bit of source-given rev, because why not. I hate crypto and rev because both are math Sorry to people who feel like this and even say so in the ictf discord ;)

## Concept

I threw in a bit of source-given rev, because why not. I hate crypto and rev because both are math Sorry to people who feel like this and even say so in the ictf discord ;)

## Objective

Reproduce the documented solution for flagtor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, sage

## Phases

### exploitation: Solution

Due to some weirdness with mutable objects, the result of sample-mask is always the same (within a single execution of the program). This means that the entire setup with a vector-matrix multiplication gives us len(flag) + 1 systems of quadratic equations, len(flag) + 1 times. Since we have so many equations, and the maximal degree of an equation is 2, we can linearize this. That is, replace every (possibly degree 2) monomial with a single, linear variable. Taking some care to incorporate the 6

**Expected:** gives us len(flag) + 1 systems of quadratic equations, len(flag) + 1 times.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/flagtor/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/flagtor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
