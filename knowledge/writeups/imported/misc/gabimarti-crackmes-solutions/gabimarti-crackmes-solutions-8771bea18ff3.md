# IOLI crackme0x07

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D08D130073A17EE`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x07.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x07.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x07.exe from this link. To solve this cackme we will only use static analysis.

## Concept

In this case, we can verify that there is no _main() function, so we proceed to search for the entry point by looking in the Ghidra symbols for the word "entry". This is because it has been compiled without the symbol names. Here you can see that the FUN_00401140() function is called and if we access it we will see that different parameters are set such as arguments, environment, access mode, etc., and finally a call to the FUN_004014d9() function that I will rename as FUN_004014d9_main() because it is the true main() of the program. Let's check if the FUN_004014d9_main() function is the true main(). Here we can see the usual structure of the other crackmes where the welcome message is displ

## Objective

Reproduce the documented solution for IOLI crackme0x07 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

In this case, we can verify that there is no _main() function, so we proceed to search for the entry point by looking in the Ghidra symbols for the word "entry". This is because it has been compiled without the symbol names. Here you can see that the FUN_00401140() function is called and if we access it we will see that different parameters are set such as arguments, environment, access mode, etc., and finally a call to the FUN_004014d9() function that I will rename as FUN_004014d9_main() becaus

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x07.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x07.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
