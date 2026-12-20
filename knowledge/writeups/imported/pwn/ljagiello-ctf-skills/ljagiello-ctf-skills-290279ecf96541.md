# criticalheap — pwnable.tw (200 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08AA4B25E00A08B6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/criticalheap.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap management program (x86-64, Full RELRO, Canary, NX, No PIE, FORTIFY) built against glibc 2.23. It maintains up to 10 entries in a global BSS array (0x604040), each 0x48 bytes, in three types: Normal (content + format string), Clock (localtime()), and System (setenv/unsetenv/getenv/realpath). Menu: 1.Create / 2.Show / 3.Rename / 4.Play / 5.Delete / 6.Exit.

## Concept

A heap management program (x86-64, Full RELRO, Canary, NX, No PIE, FORTIFY) built against glibc 2.23. It maintains up to 10 entries in a global BSS array (0x604040), each 0x48 bytes, in three types: Normal (content + format string), Clock (localtime()), and System (setenv/unsetenv/getenv/realpath). Menu: 1.Create / 2.Show / 3.Rename / 4.Play / 5.Delete / 6.Exit.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Prerequisites

- Root Cause: Creating a Clock heap calls localtime(), which internally calls tzset_internal() → tzfile_read(). When the TZ environment variable is set to a file path, glibc opens and reads that file as timezone data, storing its contents on the heap. Impact: Setting TZ=/home/critical_heap++/flag (or using TZDIR=/home/critical_heap++ + TZ=flag) and triggering localtime() loads the flag file's conten

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap management program (x86-64, Full RELRO, Canary, NX, No PIE, FORTIFY) built against glibc 2.23. It maintains up to 10 entries in a global BSS array (0x604040), each 0x48 byte
- Challenge Overview

## Tools

checksec, file

## Phases

### analysis: Recognize Challenge Overview

A heap management program (x86-64, Full RELRO, Canary, NX, No PIE, FORTIFY) built against glibc 2.23. It maintains up to 10 entries in a global BSS array (0x604040), each 0x48 bytes, in three types: Normal (content + format string), Clock (localtime()), and System (setenv/unsetenv/getenv/realpath). Menu: 1.Create / 2.Show / 3.Rename / 4.Play / 5.Delete / 6.Exit.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT read-only at runtime
  Stack:    Canary found
  NX:       NX enabled
  PIE:      No PIE (0x400000)
  FORTIFY:  Enabled              # __printf_chk blocks %n and %N$
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/criticalheap.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/criticalheap.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
