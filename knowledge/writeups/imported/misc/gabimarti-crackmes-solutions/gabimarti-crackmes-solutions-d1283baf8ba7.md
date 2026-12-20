# IOLI crackme0x00

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-928CDE6296D17047`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x00.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x00.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x00.exe from this link. We have here a simple executable that asks us for a password. Let's see how we discovered it. To analyze this file I have used only static analysis with Ghidra.

## Concept

If we place ourselves in the main() function with Ghidra, we can quickly see after asking for the password, that a value is loaded in the stack with a text string, and then another value with the memory address where the password has already been entered, then the _strcmp() function is called. The first value loaded as a parameter is precisely the password we are looking for, which corresponds to the text string "250382". If we look for this reference in memory we will quickly see the string with the password. This is more evident even if we access the Decompiler tab where the code in C clearly reveals the comparison with that text string. So this crackme is solved simply. Let's see the resu

## Objective

Reproduce the documented solution for IOLI crackme0x00 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

file, ghidra

## Phases

### analysis: Ghidra analysis

If we place ourselves in the main() function with Ghidra, we can quickly see after asking for the password, that a value is loaded in the stack with a text string, and then another value with the memory address where the password has already been entered, then the _strcmp() function is called. The first value loaded as a parameter is precisely the password we are looking for, which corresponds to the text string "250382". If we look for this reference in memory we will quickly see the string wit

**Expected:** reveals the comparison with that text string.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x00.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x00.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
