# IOLI crackme0x05

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1D1E2E9FEDAC17D`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x05.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x05.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x05.exe from this link. To solve this cackme we will only use static analysis.

## Concept

Initially the _main() function of this crackme is practically the same as the previous one. After asking us for the password, calls to _check() function to check it. But it can't be the same. Some difference will make, if not make no sense. Let's see what the _check() function does ... Well, here we can see 2 changes. The first is that the sum of the digits now has to be 0x10, that is, 16 decimal. When this sum is fulfilled, another function _parell() is called that makes a new check on the entered password. Let's see ... Here we see that it performs a binary AND operation with the value 1. This is done to find out if the number is odd or even. If the result is 0, it means that the number is

## Objective

Reproduce the documented solution for IOLI crackme0x05 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis

## Tools

ghidra

## Phases

### analysis: Ghidra analysis

Initially the _main() function of this crackme is practically the same as the previous one. After asking us for the password, calls to _check() function to check it. But it can't be the same. Some difference will make, if not make no sense. Let's see what the _check() function does ... Well, here we can see 2 changes. The first is that the sum of the digits now has to be 0x10, that is, 16 decimal. When this sum is fulfilled, another function _parell() is called that makes a new check on the ente

**Expected:** we see that it performs a binary AND operation with the value 1.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x05.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x05.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
