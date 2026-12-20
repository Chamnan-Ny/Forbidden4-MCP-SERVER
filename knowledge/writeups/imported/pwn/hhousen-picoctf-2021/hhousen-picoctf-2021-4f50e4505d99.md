# Binary Gauntlet 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F86D14D940B8862`
> Repository: HHousen/PicoCTF-2021
> Original path: Binary Exploitation/Binary Gauntlet 1/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Binary%20Gauntlet%201/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Okay, time for a challenge. gauntlet nc mercury.picoctf.net 32853 Program

## Concept

Okay, time for a challenge. gauntlet nc mercury.picoctf.net 32853 Program

## Objective

Reproduce the documented solution for Binary Gauntlet 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, ghidra

## Phases

### exploitation: Solution

1. Decompile the binary using Ghidra: main function: undefined8 main(void) { char local_78 [104]; char *local_10; local_10 = (char *)malloc(1000); printf("%p\n",local_78); fflush(stdout); fgets(local_10,1000,stdin); local_10[999] = '\0'; printf(local_10); fflush(stdout); fgets(local_10,1000,stdin); local_10[999] = '\0'; strcpy(local_78,local_10); return 0; } 2. Alright, so same program as "Binary Gauntlet 0" except the flag is not printed on a crash and the memory address of local_78 is printed

**Expected:** return 0; } 2.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Binary Exploitation/Binary Gauntlet 1/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Binary%20Gauntlet%201/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
