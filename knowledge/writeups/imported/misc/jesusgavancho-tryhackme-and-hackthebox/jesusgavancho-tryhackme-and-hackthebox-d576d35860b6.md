# Dissecting PE Headers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BC2C949ADF11760`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Dissecting PE Headers.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Dissecting%20PE%20Headers.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn about Portable Executable files and how their headers work.

## Concept

Learn about Portable Executable files and how their headers work.

## Objective

Reproduce the documented solution for Dissecting PE Headers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The DOS_STUB:
- Task 5 OPTIONAL_HEADER
- From Section Headers

## Tools

file

## Phases

### analysis: The DOS_STUB:

In the pe-tree utility, we see that the following dropdown menu after IMAGE_DOS_HEADER is the DOS STUB. Let's expand that and see what we find in there. The DOS STUB contains the message that we also see in the Hex Editor !This program cannot be run in DOS mode, as seen in the screenshot below. Please note that the size, hashes, and Entropy shown here by pe-tree are not related to the PE file; instead, it is for the particular section we are analyzing. These values are calculated based on the da

**Expected:** ubuntu@ip-10-10-131-54:~$ pe-tree Desktop/Samples/zmsuz3pinwl

e_lfanew: 0x000000f8

### analysis: Task 5  OPTIONAL_HEADER

The OPTIONAL_HEADER is also a part of the NT_HEADERS. It contains some of the most important information present in the PE headers. Let's see what it looks like in the pe-tree utility. In the Hex editor, the OPTIONAL_HEADER starts right after the end of the FILE_HEADER. Below you can see the start of the OPTIONAL_HEADER of the redline binary in the Hex Editor. Let's learn about some of the critical fields in the OPTIONAL_HEADER. _Magic:_ The Magic number tells whether the PE file is a 32-bit or

**Expected:** Subsystem: 0x0003 WINDOWS_CUI

### analysis: From Section Headers

In the previous tasks, we learned that commonly, a PE file has a .text section, a .data section, and a .rsrc section, where only the .text section has the execute flag set because it contains the code. Now take the example of the file named zmsuz3pinwl. When we open this file in pe-tree, we find that it has unconventional section names (or no names, in this case). We might think this has something to do with the tool we use to analyze the file. Therefore, let's check it using another PE analysis

**Expected:** user@machine$ pecheck zmsuz3pinwl
PE check for 'zmsuz3pinwl':
Entropy: 7.978052 (Min=0.0, Max=8.0)
MD5     hash: 1ebb1e268a462d56a389e8e1d06b4945
SHA-1   hash: 1ecc0b9f380896373e81ed166c34a89bded873b5
SHA-256 hash: 98c6cf0b129438ec62a628e8431e790b114ba0d82b76e625885ceedef286d6f5
SHA-512 hash: 6921532b4b5ed9514660eb408dfa5d28998f52aa206013546f9eb66e26861565f852ec7f04c85ae9be89e7721c4f1a5c31d2fae49b0e7fdfd20451191146614a
 entropy: 7.999788 (Min=0.0, Max=8.0)
 entropy: 7.961048 (Min=0.0, Max=8.0)
 entropy: 7.554513 (Min=0.0, Max=8.0)
.rsrc entropy: 6.938747 (Min=0.0, Max=8.0)
 entropy: 0.000000 (Min=0.0, Max=8.0)
.data entropy: 7.866646 (Min=0.0, Max=8.0)
.adata entropy: 0.000000 (Min=0.0, Max=8.0)
.
.
.
.
.
.
----------PE Sections----------

[IMAGE_SECTION_HEADER]
0x1F0      0x0   Name:                          
0x1F8      0x8   Misc:                          0x3F4000  
0x1F8      0x8   Misc_PhysicalAddress:          0x3F4000  
0x1F8      0x8   Misc_VirtualSize:              0x3F4000  
0

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Dissecting PE Headers.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Dissecting%20PE%20Headers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
