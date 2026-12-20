# re330 nobranch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3FB97C9FFCE9B078`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/re330-nobranch/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re330-nobranch/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Challenge text: This challenge is a binary that mangles a text input into a text output; we're supplied the mangled flag, and are supposed to find the input that produced that. The conceit of this challenge is that the main() function is a single giant basic block, without any branch instructions nor conditional instructions.

## Concept

Challenge text: This challenge is a binary that mangles a text input into a text output; we're supplied the mangled flag, and are supposed to find the input that produced that. The conceit of this challenge is that the main() function is a single giant basic block, without any branch instructions nor conditional instructions.

## Objective

Reproduce the documented solution for re330 nobranch and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, z3

## Phases

### exploitation: Solution

I decided to try throwing Z3 at this challenge and hope for the best. Simultaneously, my teammates attempted to transform the program into something more reversible, so we had all the angles covered! I wrote some python that would parse the dumped asm of the main() function into solver constraints. Both the script and the dumped asm---which I edited manually for easier parsing, especially around the mem reads from the text input and the mem writes to the output buffer---are included alongside th

**Expected:** output buffer---are included alongside this writeup as nobranch.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/re330-nobranch/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re330-nobranch/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
