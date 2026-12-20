# IOLI crackme0x04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19F5306F8864852D`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x04.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x04.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x04.exe from this link. To solve this cackme we will only use static analysis.

## Concept

Here we see that the _main() function, after asking us for the password, calls another _check() function to check it. Well, let's see what this _check() function does. Here we can see that the function what it does is to add the numerical values of each digit until reaching the value 0xF, that is, 15 dec. Any other combination will give wrong password. Thus, some valid password combinations can be: 87, 96, 555, 663, 4434, 33333, etc. Any combination that the sum of its digits of the value 15. Let's see ... As we can see, in this case we will not need to do any dynamic analysis.

## Objective

Reproduce the documented solution for IOLI crackme0x04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

Here we see that the _main() function, after asking us for the password, calls another _check() function to check it. Well, let's see what this _check() function does. Here we can see that the function what it does is to add the numerical values of each digit until reaching the value 0xF, that is, 15 dec. Any other combination will give wrong password. Thus, some valid password combinations can be: 87, 96, 555, 663, 4434, 33333, etc. Any combination that the sum of its digits of the value 15. Le

**Expected:** we see that the _main() function, after asking us for the password, calls another _check() function to check it.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x04.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x04.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
