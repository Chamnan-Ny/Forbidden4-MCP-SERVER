# Once unop a Dijkstar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4243895B52902DF2`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/Hack-A-Sat-Quals-2022/once-unop-a-djikstar/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/once-unop-a-djikstar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

Upon inspecting the binary, we can see multiple instructions that are nopped out. The intent of this challenge is the "fix" the original buggy binary. However, we found it easier to reverse the code and reimplement it in python. Essentially, the binary assigns weight multipliers to edges in the directed graph. We just have to reverse engineer the weights in the graph and run standard dijkstras to get the solution. The reimplementation is shown in solve.py.

## Concept

Upon inspecting the binary, we can see multiple instructions that are nopped out. The intent of this challenge is the "fix" the original buggy binary. However, we found it easier to reverse the code and reimplement it in python. Essentially, the binary assigns weight multipliers to edges in the directed graph. We just have to reverse engineer the weights in the graph and run standard dijkstras to get the solution. The reimplementation is shown in solve.py.

## Objective

Reproduce the documented solution for Once unop a Dijkstar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Final Solution

## Tools

python

## Phases

### analysis: Analysis

Upon inspecting the binary, we can see multiple instructions that are nopped out. The intent of this challenge is the "fix" the original buggy binary. However, we found it easier to reverse the code and reimplement it in python. Essentially, the binary assigns weight multipliers to edges in the directed graph. We just have to reverse engineer the weights in the graph and run standard dijkstras to get the solution. The reimplementation is shown in solve.py.

**Expected:** shown in solve.

### exploitation: Final Solution

Run with python solve.py 63-6, 58-7, 53-8, 24-15 <REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/Hack-A-Sat-Quals-2022/once-unop-a-djikstar/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/once-unop-a-djikstar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
