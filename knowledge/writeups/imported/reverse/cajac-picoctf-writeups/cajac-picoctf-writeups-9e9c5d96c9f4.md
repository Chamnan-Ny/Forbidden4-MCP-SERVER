# GDB baby step 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-208F9F396345C566`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_4.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://play.picoctf.org/practice/challenge/398

## Concept

Challenge link: https://play.picoctf.org/practice/challenge/398

## Objective

Reproduce the documented solution for GDB baby step 4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://play.picoctf.org/practice/challenge/398

**Expected:** Level: Medium
Tags: picoGym Exclusive, Reverse Engineering, X86_64
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
main calls a function that multiplies eax by a constant. 

The flag for this challenge is that constant in decimal base. 
If the constant you find is 0x1000, the flag will be <REDACTED_FLAG>.

Hints:
 1. A function can be referenced by either its name or its starting address in gdb.

### exploitation: Solution

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. List the functions in the program Disassemble the main function Then disassemble the func1 function We see that the constant is 0x3269. The flag should be in decimal format so convert it in Python: Finally, create the flag like this <REDACTED_FLAG>

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_4]
└─$ file debugger0_d
debugger0_d: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=96ad8d8a802a567a7a1a27cf9b7231e2f7fa15f7, for GNU/Linux 3.2.0, not stripped
```

**Expected:** We see that the constant is 0x3269.

### exploitation: Solution (command 2)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. List the functions in the program Disassemble the main function Then disassemble the func1 function We see that the constant is 0x3269. The flag should be in decimal format so convert it in Python: Finally, create the flag like this <REDACTED_FLAG>

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_4]
└─$ gdb -q debugger0_d
Reading symbols from debugger0_d...
(No debugging symbols found in debugger0_d)
(gdb) set disassembly-flavor intel
```

**Expected:** We see that the constant is 0x3269.

### exploitation: Solution (command 3)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. List the functions in the program Disassemble the main function Then disassemble the func1 function We see that the constant is 0x3269. The flag should be in decimal format so convert it in Python: Finally, create the flag like this <REDACTED_FLAG>

```bash
(gdb) info functions
All defined functions:

Non-debugging symbols:
0x0000000000401000  _init
0x0000000000401020  _start
0x0000000000401050  _dl_relocate_static_pie
0x0000000000401060  deregister_tm_clones
0x0000000000401090  register_tm_clones
0x00000000004010d0  __do_global_dtors_aux
0x0000000000401100  frame_dummy
0x0000000000401106  func1
0x000000000040111c  main
0x0000000000401150  __libc_csu_init
0x00000000004011c0  __libc_csu_fini
0x00000000004011c8  _fini
```

**Expected:** We see that the constant is 0x3269.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_4.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
