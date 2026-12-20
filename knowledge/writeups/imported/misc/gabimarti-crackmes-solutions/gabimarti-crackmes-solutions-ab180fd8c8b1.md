# IOLI crackme0x01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10B2FDE538F2BAF1`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x01.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x01.exe from this link. This case is very similar to the previous one. To analyze this file also I have used only static analysis with Ghidra.

## Concept

The first step is to find the entry point of the executable. Although in the previous example we have gone directly to the main() function, it could be the case that it did not exist (in these examples it does), and it may be interesting to see the entry point first. Following the calls from this entry point we will see that in the end we reach main(). As in the previous case, the key here is in the CMP where the input password is compared with a value. Unlike the previous level where it was compared to a string, here it is compared to a numeric value, represented in hexadecimal in the disassembly. The hexadecimal value 0x149a corresponds to the decimal value 5274 which is the password we ar

## Objective

Reproduce the documented solution for IOLI crackme0x01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

file, ghidra

## Phases

### analysis: Ghidra analysis

The first step is to find the entry point of the executable. Although in the previous example we have gone directly to the main() function, it could be the case that it did not exist (in these examples it does), and it may be interesting to see the entry point first. Following the calls from this entry point we will see that in the end we reach main(). As in the previous case, the key here is in the CMP where the input password is compared with a value. Unlike the previous level where it was com

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x01.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
