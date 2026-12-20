# CrackMe#01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64903AEAEDABCBAD`
> Repository: gabimarti/crackmes-solutions
> Original path: diverse/crackme-01/b1h0-CrackMe#01.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/diverse/crackme-01/b1h0-CrackMe#01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download CrackMe#01.exe from this link. To analyze this file I have used Ghidra and x64dbg, simply by trying both tools and seeing the differences. It is good to contrast and train in both static and dynamic.

## Concept

When analyzing the code of main() function we see that the challenge is separated into 3 stages. In the first stage we are asked for a Password. Once entered, we see that a loop is executed that increments each character in the string by 1. Therefore the string that will give us the solution in this first section is stored in memory with ROT + 1 In the second stage it asks for a Name and a Serial Number. The serial number appears to be derived from the sum of ASCII values decremented by 1 of each character in the name. In the third stage, the user is asked to delete the message that appears, and that is when the three levels have been passed.

## Objective

Reproduce the documented solution for CrackMe#01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis
- x64dbg analysis

## Tools

file, ghidra, x64dbg

## Phases

### analysis: Ghidra analysis

When analyzing the code of main() function we see that the challenge is separated into 3 stages. In the first stage we are asked for a Password. Once entered, we see that a loop is executed that increments each character in the string by 1. Therefore the string that will give us the solution in this first section is stored in memory with ROT + 1 In the second stage it asks for a Name and a Serial Number. The serial number appears to be derived from the sum of ASCII values decremented by 1 of eac

**Expected:** we see that the challenge is separated into 3 stages.

### analysis: x64dbg analysis

Perform the documented x64dbg analysis step.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `diverse/crackme-01/b1h0-CrackMe#01.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/diverse/crackme-01/b1h0-CrackMe#01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
