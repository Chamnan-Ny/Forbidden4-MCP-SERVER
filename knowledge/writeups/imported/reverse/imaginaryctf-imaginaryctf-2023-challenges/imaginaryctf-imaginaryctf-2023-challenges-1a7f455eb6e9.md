# typechecker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7D71BB33499AA22`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Reversing/typechecker/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/typechecker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

All you need is to make it compile without error!

## Concept

All you need is to make it compile without error!

## Objective

Reproduce the documented solution for typechecker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, sage

## Phases

### exploitation: Solution

solve.sage A lot of the types are defined using tail recursion, and it is easy to see it defines things like how strings are encoded into integers, arithmetic in GF(67) and matrix multiplication. In a nutshell, there are two constant 8x8 matrices A and B and the flag is converted into a 8x8 matrix X. The flag has length 62, so the missing part will be converted to undefined, which is same as 0. To pass the check, X must satisfy A*X=X*B (mod 67). By flattening the A*X-X*B=0 (mod 67) equations you

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Reversing/typechecker/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/typechecker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
