# Imported PDF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17FEF535BB9ECDC4`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: rev/revonaldo/writeup/WriteUp.pdf
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/revonaldo/writeup/WriteUp.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

We are given a huge archive containing a release folder. Inside, there are thousands of subdirectories named 0, 1, 2, etc. We have chal, and .so library file with random name. running , and it asked for an 8-byte input: Challenge 0: Give me 8 bytes: AAAAAAAA Wrong! Okay, classic crackme. But there are more than 1,000 of them! Decompiling main function in chal returns: int main() { dlopen("./RQzWCuJIedcgSlMkQlBll.so", 1); // Loads the random .so read(0, &input, 8); // Reads 8 bytes encrypt(&input); // Modifies input in place if (input == 0xD37BD5CDA83E6217LL) { // Compares with hardcoded hash puts("Correct!"); } } .so library just exported some basic math functions. The real meat was in the f

## Concept

We are given a huge archive containing a release folder. Inside, there are thousands of subdirectories named 0, 1, 2, etc. We have chal, and .so library file with random name. running , and it asked for an 8-byte input: Challenge 0: Give me 8 bytes: AAAAAAAA Wrong! Okay, classic crackme. But there are more than 1,000 of them! Decompiling main function in chal returns: int main() { dlopen("./RQzWCuJIedcgSlMkQlBll.so", 1); // Loads the random .so read(0, &input, 8); // Reads 8 bytes encrypt(&input); // Modifies input in place if (input == 0xD37BD5CDA83E6217LL) { // Compares with hardcoded hash puts("Correct!"); } } .so library just exported some basic math functions. The real meat was in the f

## Objective

Reproduce the documented solution for Imported PDF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HARD

## Tools

pwntools, file

## Phases

### analysis: HARD

We are given a huge archive containing a release folder. Inside, there are thousands of subdirectories named 0, 1, 2, etc. We have chal, and .so library file with random name. running , and it asked for an 8-byte input: Challenge 0: Give me 8 bytes: AAAAAAAA Wrong! Okay, classic crackme. But there are more than 1,000 of them! Decompiling main function in chal returns: int main() { dlopen("./RQzWCuJIedcgSlMkQlBll.so", 1); // Loads the random .so read(0, &input, 8); // Reads 8 bytes encrypt(&input

**Expected:** ./chal
...
encrypt
...
KEY
...
SHIFTS
...
INC_CONST
...
KEY
...
first
second
SHIFTS
...
KEY
SHIFTS
INC_CONST
...
main
...
KEY
SHIFTS
INC_CONST
...
cmp
main
...
encrypt
...
first
second
...
cmp
...
rdx, 0x...

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `rev/revonaldo/writeup/WriteUp.pdf`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/revonaldo/writeup/WriteUp.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
