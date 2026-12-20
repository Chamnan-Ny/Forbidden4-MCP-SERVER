# IOLI crackme0x06

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8300ADFF5C83A7E7`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x06.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x06.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x06.exe from this link. To solve this cackme we will only use static analysis.

## Concept

In this case, we have another new feature in the _main() function that also affects the _check() function. Let's see what the _check() function does with this new variable. So far, apparently, it does the same checks as the previous crackme. The sum of the digits has to be 0x10, that is, 16 decimal. When this sum is fulfilled, another function _parell() is called that makes a new check on the entered password. But now, in addition, it passes environment variables to do a new check. Let's see ... Now, before checking if the value is odd or even, do an additional check with the _dummy() function that checks the environment variables (we'll see below). If the expected environment variable is fo

## Objective

Reproduce the documented solution for IOLI crackme0x06 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

In this case, we have another new feature in the _main() function that also affects the _check() function. Let's see what the _check() function does with this new variable. So far, apparently, it does the same checks as the previous crackme. The sum of the digits has to be 0x10, that is, 16 decimal. When this sum is fulfilled, another function _parell() is called that makes a new check on the entered password. But now, in addition, it passes environment variables to do a new check. Let's see ...

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x06.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x06.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
