# Small Hashes Anyway

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-527631327BD707BC`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/Hack-A-Sat-Quals-2022/small-hashes-anyway/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/small-hashes-anyway/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

We are given a binary which uses the Xilinx microblaze architecture to reverse.

## Concept

We used the binary ninja plugin https://github.com/amtal/microblaze to reverse the binary. (Unfortunately, this module does not work with the subsequent challenges: Ominous Edute and Blazin' Etudes). The binary calculates crc32(flag[:i]) and compare the result with a fixed value in the binary. This flag check routine works character by character. To solve this, we can brute force each character within range [0, 255] to see which character is correct.

## Objective

Reproduce the documented solution for Small Hashes Anyway and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution

## Tools

python

## Phases

### analysis: Analysis

We used the binary ninja plugin https://github.com/amtal/microblaze to reverse the binary. (Unfortunately, this module does not work with the subsequent challenges: Ominous Edute and Blazin' Etudes). The binary calculates crc32(flag[:i]) and compare the result with a fixed value in the binary. This flag check routine works character by character. To solve this, we can brute force each character within range [0, 255] to see which character is correct.

### exploitation: Solution

The full solver is in solver.py. Run with python solver.py. The flag is <REDACTED_FLAG>.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/Hack-A-Sat-Quals-2022/small-hashes-anyway/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/small-hashes-anyway/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
