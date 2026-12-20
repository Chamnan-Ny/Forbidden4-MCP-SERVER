# GDB Test Drive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEB3D7B70122852F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Reverse_Engineering/GDB_Test_Drive.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/GDB_Test_Drive.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/273

## Concept

Challenge link: https://learn.cylabacademy.org/library/273

## Objective

Reproduce the documented solution for GDB Test Drive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/273

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Reverse Engineering, binary, gdb
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you get the flag?

Download this binary.

Here's the test drive instructions:
$ chmod +x gdbme
$ gdb gdbme
(gdb) layout asm
(gdb) break *(main+99)
(gdb) run
(gdb) jump *(main+104)

Hints:
(None)

### exploitation: Solution

We just need to follow the given instructions. First, make the file executable and start gdb When we issue layout asm we get a text based GUI-like window Then we set a breakpoint on sleep and run the program The program is now sleeping but we can force it out of the sleep by setting the instruction pointer to the next instruction after the sleep. This will continue the program and print the flag. For more information on GDB, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/GDB_Test_Drive]
└─$ chmod +x gdbme

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Reverse_Engineering/GDB_Test_Drive]
└─$ gdb gdbme
GNU gdb (Debian 12.1-4) 12.1
Copyright (C) 2022 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later 
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "x86_64-linux-gnu".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
.
Find the GDB manual and other documentation resources online at:
    .

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from gdbme...
(No debugging symbols found in gdbme)
```

**Expected:** (gdb) layout asm
...
(gdb) break *(main+99)
(gdb) run
...
(gdb) jump *(main+104)

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Reverse_Engineering/GDB_Test_Drive.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Reverse_Engineering/GDB_Test_Drive.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
