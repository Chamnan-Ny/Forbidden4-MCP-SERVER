# Binary Gauntlet 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FCC90108C3702BB`
> Repository: HHousen/PicoCTF-2021
> Original path: Binary Exploitation/Binary Gauntlet 0/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Binary%20Gauntlet%200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

This series of problems has to do with binary protections and how they affect exploiting a very simple program. How far can you make it in the gauntlet? gauntlet nc mercury.picoctf.net 37752 gauntlet

## Concept

This series of problems has to do with binary protections and how they affect exploiting a very simple program. How far can you make it in the gauntlet? gauntlet nc mercury.picoctf.net 37752 gauntlet

## Objective

Reproduce the documented solution for Binary Gauntlet 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, file, ghidra

## Phases

### exploitation: Solution

1. Decompile the binary using Ghidra. main function: undefined8 main(void) { char local_88 [108]; gid_t local_1c; FILE *local_18; char *local_10; local_10 = (char *)malloc(1000); local_18 = fopen("flag.txt","r"); if (local_18 == (FILE *)0x0) { puts( "Flag File is Missing. Problem is Misconfigured, please contact an Admin if you are runningthis on the shell server." ); /* WARNING: Subroutine does not return */ exit(0); } fgets(flag,0x40,local_18); signal(0xb,sigsegv_handler); local_1c = getegid()

**Expected:** return 0; } sigsegv_handler function: void sigsegv_handler(void) { fprintf(stderr,"%s\n",flag); fflush(stderr); /* WARNING: Subroutine does not return */ exit(1); } 2.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Binary Exploitation/Binary Gauntlet 0/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Binary%20Gauntlet%200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
