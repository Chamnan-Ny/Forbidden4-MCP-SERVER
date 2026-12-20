# Critical Heap++ — pwnable.tw (600 pts) - Post-Shell: Getting the Real Flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFCAF058E73F7668`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/criticalheap_pp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap_pp.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap management program (x86-64, Full RELRO, Canary, NX, no PIE base 0x400000) linked against glibc 2.23. It maintains up to 10 heap slots (in a BSS array at 0x604040, each 0x48 bytes) with three types: Normal, Clock, and System. The binary contains no explicit free() calls — all heap frees happen indirectly through libc internals (setenv/realloc, localtime/tzset, realpath).

## Concept

A heap management program (x86-64, Full RELRO, Canary, NX, no PIE base 0x400000) linked against glibc 2.23. It maintains up to 10 heap slots (in a BSS array at 0x604040, each 0x48 bytes) with three types: Normal, Clock, and System. The binary contains no explicit free() calls — all heap frees happen indirectly through libc internals (setenv/realloc, localtime/tzset, realpath).

## Objective

Apply the documented Post-Shell: Getting the Real Flag technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap management program (x86-64, Full RELRO, Canary, NX, no PIE base 0x400000) linked against glibc 2.23. It maintains up to 10 heap slots (in a BSS array at 0x604040, each 0x48
- Challenge Overview
- The shell runs as uid=1000. The real flag is owned by uid=1001 with mode 400: Execute: cd /home/critical_heap++ && ./get_flag → enter "Crazy heap !!" → prints the real flag.
- Post-Shell: Getting the Real Flag

## Tools

checksec

## Phases

### analysis: Recognize Post-Shell: Getting the Real Flag

The shell runs as uid=1000. The real flag is owned by uid=1001 with mode 400: Execute: cd /home/critical_heap++ && ./get_flag → enter "Crazy heap !!" → prints the real flag.

### exploitation: Post-Shell: Getting the Real Flag

Apply the documented post-shell: getting the real flag technique with challenge-specific parameters and inspect the result.

**Expected:** -r-------- 1 1001 1001   43 .You_found_the_fl4g
-r-sr-xr-x 1 1001 1001 9232 get_flag          # setuid 1001

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/criticalheap_pp.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap_pp.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap_pp.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap_pp.md#post-shell-getting-the-real-flag

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
