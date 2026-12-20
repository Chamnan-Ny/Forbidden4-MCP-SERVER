# asm3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDC638E84B37EE06`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/asm3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/72

## Concept

Challenge link: https://learn.cylabacademy.org/library/72

## Objective

Reproduce the documented solution for asm3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solutions
- Solutions (command 2)
- Solutions (command 3)

## Tools

python, gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/72

**Expected:** Level: Hard
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C

Description:
What does asm3(0xc264bd5c, 0xb5a06caa, 0xad761175) return? 

Submit the flag as a hexadecimal value (starting with '0x'). 

NOTE: Your submission for this question will NOT be in the normal flag format.

Source

Hints:
1. more(?) registers

### exploitation: Solutions

In case you need a little x86 assembly refresher, see the asm1 challenge. Also, the general stack layout after a function is called is described in the asm2 challenge. Finally, in this challenge we need to remember that there is also 16-bit and 8-versions of the general purpose-registers. For example, EAX is a 32-bit register. The lower half of EAX is AX, a 16-bit register. AX is divided into two 8-bit registers, AH and AL (a-high and a-low). The situation is mostly the same for the other genera

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm3]
└─$ as -g --gstabs --32 -o asm3.o asm3.s

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm3]
└─$ ld -m elf_i386 -o asm3 asm3.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm3]
└─$ file asm3
asm3: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), statically linked, not stripped
```

**Expected:** asm3:
    :    push   ebp
    :    mov    ebp,esp
    :    xor    eax,eax                      
    :    mov    ah,BYTE PTR [ebp+0x9]
    :    shl    ax,0x10
    :   sub    al,BYTE PTR [ebp+0xd]
    :   add    ah,BYTE PTR [ebp+0xf]
    :   xor    ax,WORD PTR [ebp+0x10]
    :   nop
    :   pop    ebp
    :   ret
...
.text 

    .code32
    .intel_syntax
    .globl _start
    .type Asm3, @function

    Asm3:
        push   %ebp
        mov    %ebp, %esp
        xor    %eax, %eax
        mov    %ah, BYTE PTR [%ebp+0x9]
        shl    %ax, 0x10
        sub    %al, BYTE PTR [%ebp+0xd]
        add    %ah, BYTE PTR [%ebp+0xf]
        xor    %ax, WORD PTR [%ebp+0x10]
        nop
        pop    %ebp
        ret    

    _start:
        push   0xad761175
        push   0xb5a06caa
        push   0xc264bd5c
        call   Asm3
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0xa4e1    
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp

### exploitation: Solutions (command 2)

In case you need a little x86 assembly refresher, see the asm1 challenge. Also, the general stack layout after a function is called is described in the asm2 challenge. Finally, in this challenge we need to remember that there is also 16-bit and 8-versions of the general purpose-registers. For example, EAX is a 32-bit register. The lower half of EAX is AX, a 16-bit register. AX is divided into two 8-bit registers, AH and AL (a-high and a-low). The situation is mostly the same for the other genera

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm3]
└─$ gdb -q ./asm3
GEF for linux ready, type `gef' to start, `gef config' to configure
88 commands loaded and 5 functions added for GDB 13.2 in 0.00ms using Python engine 3.11
Reading symbols from ./asm3...
gef➤  disas _start
Dump of assembler code for function _start:
   0x08049019 :     push   0xad761175
   0x0804901e :     push   0xb5a06caa
   0x08049023 :    push   0xc264bd5c
   0x08049028 :    call   0x8049000 
   0x0804902d :    nop
End of assembler dump.
gef➤  break *0x0804902d
Breakpoint 1 at 0x804902d: file asm3.s, line 26.
```

**Expected:** asm3:
    :    push   ebp
    :    mov    ebp,esp
    :    xor    eax,eax                      
    :    mov    ah,BYTE PTR [ebp+0x9]
    :    shl    ax,0x10
    :   sub    al,BYTE PTR [ebp+0xd]
    :   add    ah,BYTE PTR [ebp+0xf]
    :   xor    ax,WORD PTR [ebp+0x10]
    :   nop
    :   pop    ebp
    :   ret
...
.text 

    .code32
    .intel_syntax
    .globl _start
    .type Asm3, @function

    Asm3:
        push   %ebp
        mov    %ebp, %esp
        xor    %eax, %eax
        mov    %ah, BYTE PTR [%ebp+0x9]
        shl    %ax, 0x10
        sub    %al, BYTE PTR [%ebp+0xd]
        add    %ah, BYTE PTR [%ebp+0xf]
        xor    %ax, WORD PTR [%ebp+0x10]
        nop
        pop    %ebp
        ret    

    _start:
        push   0xad761175
        push   0xb5a06caa
        push   0xc264bd5c
        call   Asm3
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0xa4e1    
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp

### exploitation: Solutions (command 3)

In case you need a little x86 assembly refresher, see the asm1 challenge. Also, the general stack layout after a function is called is described in the asm2 challenge. Finally, in this challenge we need to remember that there is also 16-bit and 8-versions of the general purpose-registers. For example, EAX is a 32-bit register. The lower half of EAX is AX, a 16-bit register. AX is divided into two 8-bit registers, AH and AL (a-high and a-low). The situation is mostly the same for the other genera

```bash
gef➤  run
```

**Expected:** asm3:
    :    push   ebp
    :    mov    ebp,esp
    :    xor    eax,eax                      
    :    mov    ah,BYTE PTR [ebp+0x9]
    :    shl    ax,0x10
    :   sub    al,BYTE PTR [ebp+0xd]
    :   add    ah,BYTE PTR [ebp+0xf]
    :   xor    ax,WORD PTR [ebp+0x10]
    :   nop
    :   pop    ebp
    :   ret
...
.text 

    .code32
    .intel_syntax
    .globl _start
    .type Asm3, @function

    Asm3:
        push   %ebp
        mov    %ebp, %esp
        xor    %eax, %eax
        mov    %ah, BYTE PTR [%ebp+0x9]
        shl    %ax, 0x10
        sub    %al, BYTE PTR [%ebp+0xd]
        add    %ah, BYTE PTR [%ebp+0xf]
        xor    %ax, WORD PTR [%ebp+0x10]
        nop
        pop    %ebp
        ret    

    _start:
        push   0xad761175
        push   0xb5a06caa
        push   0xc264bd5c
        call   Asm3
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0xa4e1    
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/asm3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
