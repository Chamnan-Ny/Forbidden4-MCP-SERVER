# ARMssembly 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B322196A58D01B10`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/ARMssembly_0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/160

## Concept

Before analysing the actual assembler code we might need a little ARM refresher. Registers In ARMv8 there are 31 general purpose registers. These can be used as 64-bit X-registers (called X0 through X30) or as 32-bit W-registers (called W0 through W30). This is just two separate ways of looking at the same registers. The SP-register is the stack pointer. It is used as the base address for loads and stores. Instructions If we simplify somewhat, the instruction format looks like this: MNEMONIC , , . For example ADD X0, 11, 22 will add 11 and 12 and store the result in the X0-register. The register is usually the "destination" where the result is stored. The result is stored "to the left" in th

## Objective

Reproduce the documented solution for ARMssembly 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution #1 - Compile and emulate the program
- Solution #1 - Compile and emulate the program (command 2)
- Solution #2 - Manual analysis

## Tools

strings, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/160

**Expected:** Level: Medium
Points: 40
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN MCGUIRE

Description:
What integer does this program print with arguments 182476535 and 3742084308? 

File: chall.S 
Flag format: <REDACTED_FLAG> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED_FLAG>)

Hints:
1. Simple compare

### exploitation: Solution #1 - Compile and emulate the program

To some extent, the easiest way to solve this challenge is to compile the code and then emulate the program to find out what the result is. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it wi

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_0]
└─$ aarch64-linux-gnu-as -o chall.o chall.S

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_0]
└─$ aarch64-linux-gnu-gcc -static -o chall chall.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_0]
└─$ file chall
chall: ELF 64-bit LSB executable, ARM aarch64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=18151f0592a38d1c12e3567b2c6f8183e0de1d8c, for GNU/Linux 3.7.0, not stripped
```

**Expected:** the result is.

### exploitation: Solution #1 - Compile and emulate the program (command 2)

To some extent, the easiest way to solve this challenge is to compile the code and then emulate the program to find out what the result is. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it wi

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_0]
└─$ ./chall 182476535 3742084308
Result: 3742084308
```

**Expected:** the result is.

### exploitation: Solution #2 - Manual analysis

Before analysing the actual assembler code we might need a little ARM refresher. Registers In ARMv8 there are 31 general purpose registers. These can be used as 64-bit X-registers (called X0 through X30) or as 32-bit W-registers (called W0 through W30). This is just two separate ways of looking at the same registers. The SP-register is the stack pointer. It is used as the base address for loads and stores. Instructions If we simplify somewhat, the instruction format looks like this: MNEMONIC , ,

**Expected:** main:
    stp x29, x30, [sp, -48]!
    add x29, sp, 0
    str x19, [sp, 16]
    str w0, [x29, 44]                   
    str x1, [x29, 32]                   
    ldr x0, [x29, 32]
    add x0, x0, 8                       # Point to arg1 on stack
    ldr x0, [x0]                        # x0 = arg1
    bl  atoi                            # Call atoi (convert arg1 to int)
    mov w19, w0                         # Store result of function call (arg1) in w19
    ldr x0, [x29, 32]                   
    add x0, x0, 16                      # Point to arg2 on stack
    ldr x0, [x0]                        # x0 = arg2
    bl  atoi                            # Call atoi (convert arg2 to int)
    mov w1, w0                          # Store result of function call (arg2) in w1
    mov w0, w19                         # w0 = w19 (i.e. arg1)
    bl  func1
    mov w1, w0                          # Store result of function call in w1
    adrp    x0, .LC0
    add x0, x0, :lo12:.LC0
    bl  pr
...
func1:
    sub sp, sp, #16                     # Allocate space on stack (16 bytes)
    str w0, [sp, 12]                    # (sp+12) = arg1 
    str w1, [sp, 8]                     # (sp+8) = ar

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/ARMssembly_0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
