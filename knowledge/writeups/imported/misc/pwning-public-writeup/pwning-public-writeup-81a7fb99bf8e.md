# online nonogram

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B4DCC27058B8562`
> Repository: pwning/public-writeup
> Original path: twctf2020/online_nonogram/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/online_nonogram/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

While adding a new puzzle, the program would read the puzzle first into a global array without check the size of input, and then copy expected number of bytes (not the actual number of bytes given as input) to the dynamically allocated memory. Since the global array was of 1024 bytes, which wass immediate

## Concept

While adding a new puzzle, the program would read the puzzle first into a global array without check the size of input, and then copy expected number of bytes (not the actual number of bytes given as input) to the dynamically allocated memory. Since the global array was of 1024 bytes, which wass immediate

## Objective

Reproduce the documented solution for online nonogram and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

We first make a new puzzle of size n = 96, such that (n*n 1024, and give 1024 bytes as input (all null except for the last 12 bytes - which are 0xff). This will copy more than 1024 bytes into the allocated memory, thus copying the heap address where the vector is pointing to. While playing the newly added puzzle, it first prints the board in the column-major order (print number of consecutive 1's) and here our input basically makes it easy for us to recover the vector pointer addresses from just

**Expected:** show puzzle, we can leak the libc address.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/online_nonogram/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/online_nonogram/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
