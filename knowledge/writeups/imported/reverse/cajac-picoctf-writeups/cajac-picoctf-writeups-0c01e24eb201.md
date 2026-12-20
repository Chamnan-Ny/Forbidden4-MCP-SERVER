# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCD5754A0530A7D4`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-4.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/394

## Concept

Challenge link: https://learn.cylabacademy.org/library/394

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/394

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, X86_64
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you figure out what is in the eax register? 

Put your answer in the picoCTF flag format: <REDACTED_FLAG>
If the answer was 0x11 your flag would be <REDACTED_FLAG>

Hints:
1. Don't tell anyone I told you this, but you can solve this problem without understanding the compare/jump relationship.
2. Of course, if you're really good, you'll only need one attempt to solve this problem.

### exploitation: Solution

Study the assembler listing to figure out what happens. The interesting lines are prefixed with through . The RBP register points to the current stack frame. In more detail the following happens: The stack at position rbp-0x4 is set to 0x9fe1a Then the value at position rbp-0x4 is compared with the value 0x2710 If the value at position rbp-0x4 is less than or equal to the value 0x2710 (which it isn't), jump to The value at position rbp-0x4 is subtracted by 0x65 Then jump to where the value is co

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Bit-O-Asm-4]
└─$ python
Python 3.10.9 (main, Dec 7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 0x9fe1a - 0x65
654773
```

**Expected:** : endbr64 
: push rbp
: mov rbp,rsp
: mov DWORD PTR [rbp-0x14],edi
: mov QWORD PTR [rbp-0x20],rsi
: mov DWORD PTR [rbp-0x4],0x9fe1a
: cmp DWORD PTR [rbp-0x4],0x2710
: jle 0x55555555514e

: sub DWORD PTR [rbp-0x4],0x65
: jmp 0x555555555152

: add DWORD PTR [rbp-0x4],0x65
: mov eax,DWORD PTR [rbp-0x4]
: pop rbp
: ret

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-4.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
