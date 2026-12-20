# IOLI crackme0x03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A1DA8CA1ADF9CC0`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x03.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x03.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x03.exe from this link. To solve this cackme we will only use static analysis.

## Concept

WTF When looking at the code I am surprised, it is practically the same !!! But no! it is not exactly the same. If we can see that the operations are the same, so the password is also the same as the previous crackme, that is 338724, but there is a difference. Password checking is done within a function. A merely anecdotal and irrelevant fact to find the solution, but that we will also look to confirm what we see. Here we can check that the _test() function does the expected comparison, but calls another function called _shift() with a text string that we can clearly see is obfuscated or encrypted. Analyzing the _shift() function (after giving understandable names to variables) we can clearl

## Objective

Reproduce the documented solution for IOLI crackme0x03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

WTF When looking at the code I am surprised, it is practically the same !!! But no! it is not exactly the same. If we can see that the operations are the same, so the password is also the same as the previous crackme, that is 338724, but there is a difference. Password checking is done within a function. A merely anecdotal and irrelevant fact to find the solution, but that we will also look to confirm what we see. Here we can check that the _test() function does the expected comparison, but call

**Expected:** we see.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x03.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x03.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
