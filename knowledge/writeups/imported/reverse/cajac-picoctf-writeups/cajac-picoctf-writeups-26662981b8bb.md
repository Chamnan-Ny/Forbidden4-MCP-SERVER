# asm1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B47A311C035AE514`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/asm1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/20

## Concept

Before analysing the actual source code we might need a little x86 assembly refresher:

## Objective

Reproduce the documented solution for asm1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Instructions
- Build, run and debug the code
- Build, run and debug the code (command 2)

## Tools

python, gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/20

**Expected:** Level: Medium
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C

Description:
What does asm1(0x345) return? 

Submit the flag as a hexadecimal value (starting with '0x'). 

NOTE: Your submission for this question will NOT be in the normal flag format. 

Source

Hints:
1. assembly conditions

### analysis: Instructions

Assembly listings can be in two different syntaxes: AT&T Syntax versus Intel Syntax. The code in these challenges uses Intel syntax where the general instruction format is INSTR . For example sub eax,0x12 will subtract 12 from the EAX-register. That is, EAX = EAX - 12. Common instructions: add - Integer Addition cmp - Compare je - Jump if equal jne - Jump if not equal jg - Jump if greater than jge - Jump if greater than or equal to jl - Jump if less than jle - Jump if less than or equal to mov -

**Expected:** asm1:
    :    push   ebp                          # Store base pointer on stack
    :    mov    ebp,esp                      # Set stack pointer
    :    cmp    DWORD PTR [ebp+0x8],0x37a    # Compare arg1 (that is 0x345) with 0x37a
    :   jg     0x512               # Jump if 0x345 > 0x37a, this is not the case so we don't jump
    :   cmp    DWORD PTR [ebp+0x8],0x345    # Compare arg1 (that is 0x345) with 0x345
    :   jne    0x50a               # Jump if 0x345 != 0x345, this is not the case so we don't jump
    :   mov    eax,DWORD PTR [ebp+0x8]      # Set EAX to 0x345
    :   add    eax,0x3                      # Add 3 to EAX, that is EAX is now 0x348
    :   jmp    0x529               # Jump to 
    :   mov    eax,DWORD PTR [ebp+0x8]
    :   sub    eax,0x3
    :   jmp    0x529 
    :   cmp    DWORD PTR [ebp+0x8],0x5ff
    :   jne    0x523 
    :   mov    ea

### analysis: Build, run and debug the code

An alternative solution is to build, run and debug the code. This will mainly come in handy in the more advanced asm challenges later on. However, we cannot assemble the code above as is. It needs to be changed in a number of ways. We need to: Add labels (Case_xx:) for each Remove the hex offset and refer to the label instead Add % before the registers, eax => %eax Add instructions to the assembler about the output format, for exampel .code32 for 32-bit code Add a _start label where we call the

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm1]
└─$ as -g --gstabs --32 -o test.o test_wrapper.s
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm1, @function

    Asm1:
        push   %ebp
        mov    %ebp, %esp
        cmp    DWORD PTR [%ebp+0x8], 0x37a
        jg     Case_37
        cmp    DWORD PTR [%ebp+0x8], 0x345
        jne    Case_29
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        jmp    Case_60
        
    Case_29:
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60

    Case_37:    
        cmp    DWORD PTR [%ebp+0x8], 0x5ff
        jne    Case_54
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60
        
    Case_54:    
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        
    Case_60:
        pop    %ebp
        ret    

    _start:
        push  0x345
        call Asm1
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x348     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcffc  →  0x0000034

### analysis: Build, run and debug the code (command 2)

An alternative solution is to build, run and debug the code. This will mainly come in handy in the more advanced asm challenges later on. However, we cannot assemble the code above as is. It needs to be changed in a number of ways. We need to: Add labels (Case_xx:) for each Remove the hex offset and refer to the label instead Add % before the registers, eax => %eax Add instructions to the assembler about the output format, for exampel .code32 for 32-bit code Add a _start label where we call the

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm1]
└─$ ld -m elf_i386 -o test test.o
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm1, @function

    Asm1:
        push   %ebp
        mov    %ebp, %esp
        cmp    DWORD PTR [%ebp+0x8], 0x37a
        jg     Case_37
        cmp    DWORD PTR [%ebp+0x8], 0x345
        jne    Case_29
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        jmp    Case_60
        
    Case_29:
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60

    Case_37:    
        cmp    DWORD PTR [%ebp+0x8], 0x5ff
        jne    Case_54
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60
        
    Case_54:    
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        
    Case_60:
        pop    %ebp
        ret    

    _start:
        push  0x345
        call Asm1
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x348     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcffc  →  0x0000034

### analysis: Build, run and debug the code (command 3)

An alternative solution is to build, run and debug the code. This will mainly come in handy in the more advanced asm challenges later on. However, we cannot assemble the code above as is. It needs to be changed in a number of ways. We need to: Add labels (Case_xx:) for each Remove the hex offset and refer to the label instead Add % before the registers, eax => %eax Add instructions to the assembler about the output format, for exampel .code32 for 32-bit code Add a _start label where we call the

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm1]
└─$ gdb -q ./test
GEF for linux ready, type `gef' to start, `gef config' to configure
88 commands loaded and 5 functions added for GDB 13.2 in 0.00ms using Python engine 3.11
Reading symbols from ./test...

gef➤  disas _start
Dump of assembler code for function _start:
   0x0804903e :     push   0x345
   0x08049043 :     call   0x8049000 
   0x08049048 :    nop
End of assembler dump.

gef➤  break *0x08049048
Breakpoint 1 at 0x8049048: file test_wrapper.s, line 42.
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm1, @function

    Asm1:
        push   %ebp
        mov    %ebp, %esp
        cmp    DWORD PTR [%ebp+0x8], 0x37a
        jg     Case_37
        cmp    DWORD PTR [%ebp+0x8], 0x345
        jne    Case_29
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        jmp    Case_60
        
    Case_29:
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60

    Case_37:    
        cmp    DWORD PTR [%ebp+0x8], 0x5ff
        jne    Case_54
        mov    %eax, DWORD PTR [%ebp+0x8]
        sub    %eax, 0x3
        jmp    Case_60
        
    Case_54:    
        mov    %eax, DWORD PTR [%ebp+0x8]
        add    %eax, 0x3
        
    Case_60:
        pop    %ebp
        ret    

    _start:
        push  0x345
        call Asm1
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x348     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcffc  →  0x0000034

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/asm1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
