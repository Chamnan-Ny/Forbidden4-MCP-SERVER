# unfactored

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7098343076A3A32`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Reversing/unfactored/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/unfactored/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

Something in the challenge is unfactored for sure, but does it really matter if everything else is factor? Usage: ./ictf.unfactored

## Concept

Something in the challenge is unfactored for sure, but does it really matter if everything else is factor? Usage: ./ictf.unfactored

## Objective

Reproduce the documented solution for unfactored and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, sage

## Phases

### exploitation: Solution

This is a challenge written in factor, a stack-based language. You can easily figure out the languages/runtime from the strings in the binary, and the VM can be inspected in source code form. Upon finding the VM bytecode and reverse engineering it a bit, you can figure out that it performs 255 (+ 1 incorrect one) polynomial evaluations over GF(2^8) with defining polynomial x^8 + x^4 + x^3 + x^2 + 1 by translating everything to matrix form and evaluating the polynomials there. Afterwards, it simp

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Reversing/unfactored/README.md`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Reversing/unfactored/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
