# crackme-easy-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3AD9BF2B4094F5FB`
> Repository: gabimarti/crackmes-solutions
> Original path: diverse/crackme-easy/b1h0-crackme-easy-1.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/diverse/crackme-easy/b1h0-crackme-easy-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Download crackme-easy-1 from this link. I am going to solve this crackme using only static analysis and I am also going to generate a small program to give us the solution to the password we need.

## Concept

After doing a first analysis we see that the code simply asks us for a password and that to check if it is correct it does a encrypt of our string and finally make a comparison with a encrypted value. The code generated in C has been analyzed replacing the different variables with understandable names to better understand the code and what it is doing. The string is encrypted by storing the sum of the ASCII values of each digit in memory. For each new digit the previous value is multiplied by 64, then the ASCII value of the current character is added and the module (remainder) of the division is obtained by 10000000, storing this value for the next iteration. So, in this example, we simulate

## Objective

Reproduce the documented solution for crackme-easy-1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

After doing a first analysis we see that the code simply asks us for a password and that to check if it is correct it does a encrypt of our string and finally make a comparison with a encrypted value. The code generated in C has been analyzed replacing the different variables with understandable names to better understand the code and what it is doing. The string is encrypted by storing the sum of the ASCII values of each digit in memory. For each new digit the previous value is multiplied by 64

**Expected:** we see that the code simply asks us for a password and that to check if it is correct it does a encrypt of our string and finally make a comparison with a encrypted value.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `diverse/crackme-easy/b1h0-crackme-easy-1.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/diverse/crackme-easy/b1h0-crackme-easy-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
