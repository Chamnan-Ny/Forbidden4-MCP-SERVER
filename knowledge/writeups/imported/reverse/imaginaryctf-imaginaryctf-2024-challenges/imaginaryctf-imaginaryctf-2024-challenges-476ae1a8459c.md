# vokram

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3C85CA26D82E64C`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Reversing/vokram/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/vokram/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

Can you find what this (very inefficient) VM is doing?

## Concept

Can you find what this (very inefficient) VM is doing?

## Objective

Reproduce the documented solution for vokram and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The VM implements Markov algorithm, and the flag checker does these steps: 1. Convert the flag into a ternary string 2. Apply (mod 3) lfsr state transition N times 3. Check if the result matches a certain ternary string So you can find the N and the lfsr taps by analyzing the substitution rules, then it is easy to reverse the state transition and get the flag. It is possible to inspect the intermediate states and solve a linear equation to find its transition matrix instead.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Reversing/vokram/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/vokram/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
