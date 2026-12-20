# Bit-O-Asm-1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-445EF6FB7B7D0D81`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/391

## Concept

Challenge link: https://learn.cylabacademy.org/library/391

## Objective

Reproduce the documented solution for Bit-O-Asm-1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/391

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
1. As with most assembly, there is a lot of noise in the instruction dump.  
   Find the one line that pertains to this question and don't second guess yourself!

### exploitation: Solution

Study the assembly listing to figure out what happens. The interesting line is prefixed with . For more information on the x64 instruction set, see references below. The flag should be in decimal format so convert it in Python: Finally, create the flag like this <REDACTED_FLAG>

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Bit-O-Asm-1]
└─$ python
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 0x30
48
```

**Expected:** :     endbr64 
:     push   rbp
:     mov    rbp,rsp
:     mov    DWORD PTR [rbp-0x4],edi
:    mov    QWORD PTR [rbp-0x10],rsi
:    mov    eax,0x30
:    pop    rbp
:    ret

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/392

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
1. PTR's or 'pointers', reference a location in memory where values can be stored.

### exploitation: Solution

Study the assembler listing to figure out what happens. The interesting line is prefixed with . The RBP register points to the current stack frame. For more information on the x64 instruction set, see references below. The flag should be in decimal format so convert it in Python: Finally, create the flag like this <REDACTED_FLAG>

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Bit-O-Asm-2]
└─$ python
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 0x9fe1a
654874
```

**Expected:** :     endbr64 
:     push   rbp
:     mov    rbp,rsp
:     mov    DWORD PTR [rbp-0x14],edi
:    mov    QWORD PTR [rbp-0x20],rsi
:    mov    DWORD PTR [rbp-0x4],0x9fe1a
:    mov    eax,DWORD PTR [rbp-0x4]
:    pop    rbp
:    ret

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/393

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
1. Not everything in this disassembly listing is optimal.

### exploitation: Solution

Study the assembler listing to figure out what happens. The interesting lines are prefixed with through . The RBP register points to the current stack frame. In more detail the following happens: The stack at position rbp-0xc is set to 0x9fe1a The stack at position rbp-0x8 is set to 0x4 EAX is set to the value at position rbp-0xc (i.e. 0x9fe1a) EAX is multiplied with the value at position rbp-0x8 (i.e. 0x4) 0x1f5 is added to EAX For more information on the x64 instruction set, see references bel

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/Bit-O-Asm-3]
└─$ python
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> 0x9fe1a*4 + 0x1f5
2619997
```

**Expected:** :     endbr64 
:     push   rbp
:     mov    rbp,rsp
:     mov    DWORD PTR [rbp-0x14],edi
:    mov    QWORD PTR [rbp-0x20],rsi
:    mov    DWORD PTR [rbp-0xc],0x9fe1a
:    mov    DWORD PTR [rbp-0x8],0x4
:    mov    eax,DWORD PTR [rbp-0xc]
:    imul   eax,DWORD PTR [rbp-0x8]
:    add    eax,0x1f5
:    mov    DWORD PTR [rbp-0x4],eax
:    mov    eax,DWORD PTR [rbp-0x4]
:    pop    rbp
:    ret

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-1.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-2.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/Bit-O-Asm-3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
