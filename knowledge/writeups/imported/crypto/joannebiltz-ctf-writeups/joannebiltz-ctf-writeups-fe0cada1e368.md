# We Mighty, We Meek (crack, 24 solves, 100 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1730DABFBE203812`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_Pointer_Overflow/crack_we_mighty_we_meek/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crack_we_mighty_we_meek/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2023 Pointer Overflow
**Difficulty:** 

## Description

Crack the password for the excel file and find the flag.

## Concept

Crack the password for the excel file and find the flag.

## Objective

Reproduce the documented solution for We Mighty, We Meek (crack, 24 solves, 100 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

file, john

## Phases

### enumeration: Enumeration

This was a tough challenge and very much a collaborative effort to solve. We changed the extension to .xlsx and tried opening in Excel. It worked but the file is password protected. While researching Microsoft password protected files we found office2john.py. We used office2john.py to hash the excel file. crack1.xlsx:$office$201310000025616912a7246e4f68e941d6c46fc6e08a4832260c3a993eaaef1546b8089d588fbe8*94d51fe5b72f73d422fba69b6f32fa32e363aa5c94ba41b4f86e821a04a21774 We found the encryption meta

Documented artifact:

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_Pointer_Overflow/crack_we_mighty_we_meek/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crack_we_mighty_we_meek/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
