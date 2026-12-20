# asm2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE85FC35DED253B8`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2019/Reverse_Engineering/asm2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/16

## Concept

In case you need a little x86 assembly refresher, see the previous challenge. In this challenge we need to remember the general stack layout in 32-bit mode after a function is called: Now, lets look at the assembly source of the asm2 function. It it not obvious what the value of EAX it when the function returns. Let's create a small Python script that does the calculation for us: When we run it. we see that the value is 0x105.

## Objective

Reproduce the documented solution for asm2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Manual analysis of the assembly source
- Manual analysis of the assembly source (command 2)
- Build, run and debug the code

## Tools

python, gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/16

**Expected:** Level: Hard
Tags: picoCTF 2019, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SANJAY C

Description:
What does asm2(0xc,0x15) return? 

Submit the flag as a hexadecimal value (starting with '0x'). 

NOTE: Your submission for this question will NOT be in the normal flag format.

Source

Hints:
1. assembly conditions

### exploitation: Manual analysis of the assembly source

In case you need a little x86 assembly refresher, see the previous challenge. In this challenge we need to remember the general stack layout in 32-bit mode after a function is called: Now, lets look at the assembly source of the asm2 function. It it not obvious what the value of EAX it when the function returns. Let's create a small Python script that does the calculation for us: When we run it. we see that the value is 0x105.

```python
#!/usr/bin/python

LV1 = 0x15
LV2 = 0xC

while (LV2 <= 0xA3D3):
    LV1 += 1
    LV2 += 0xAF
    
print(hex(LV1))
```

**Expected:** asm2:
    :    push   ebp
    :    mov    ebp,esp
    :    sub    esp,0x10                     # Allocate space on stack
    :    mov    eax,DWORD PTR [ebp+0xc]      # EAX = Param 2, that is 0x15
    :    mov    DWORD PTR [ebp-0x4],eax      # Local Var 1 = EAX, that is 0x15
    :   mov    eax,DWORD PTR [ebp+0x8]      # EAX = Param 1, that is 0xC
    :   mov    DWORD PTR [ebp-0x8],eax      # Local Var 2 = EAX, that is 0xC
    :   jmp    0x50c               # Jump to 
    :   add    DWORD PTR [ebp-0x4],0x1      # Local Var 1 += 1
    :   add    DWORD PTR [ebp-0x8],0xaf     # Local Var 2 += 0xAF
    :   cmp    DWORD PTR [ebp-0x8],0xa3d3   # Compare Local Var 2 and 0xa3d3
    :   jle    0x501               # If Local Var 2 
    :   mov    eax,DWORD PTR [ebp-0x4]      # EAX = Local Var 1
    :   leave  
    :   ret

### exploitation: Manual analysis of the assembly source (command 2)

In case you need a little x86 assembly refresher, see the previous challenge. In this challenge we need to remember the general stack layout in 32-bit mode after a function is called: Now, lets look at the assembly source of the asm2 function. It it not obvious what the value of EAX it when the function returns. Let's create a small Python script that does the calculation for us: When we run it. we see that the value is 0x105.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm2]
└─$ ./asm2.py
0x105
```

**Expected:** asm2:
    :    push   ebp
    :    mov    ebp,esp
    :    sub    esp,0x10                     # Allocate space on stack
    :    mov    eax,DWORD PTR [ebp+0xc]      # EAX = Param 2, that is 0x15
    :    mov    DWORD PTR [ebp-0x4],eax      # Local Var 1 = EAX, that is 0x15
    :   mov    eax,DWORD PTR [ebp+0x8]      # EAX = Param 1, that is 0xC
    :   mov    DWORD PTR [ebp-0x8],eax      # Local Var 2 = EAX, that is 0xC
    :   jmp    0x50c               # Jump to 
    :   add    DWORD PTR [ebp-0x4],0x1      # Local Var 1 += 1
    :   add    DWORD PTR [ebp-0x8],0xaf     # Local Var 2 += 0xAF
    :   cmp    DWORD PTR [ebp-0x8],0xa3d3   # Compare Local Var 2 and 0xa3d3
    :   jle    0x501               # If Local Var 2 
    :   mov    eax,DWORD PTR [ebp-0x4]      # EAX = Local Var 1
    :   leave  
    :   ret

### analysis: Build, run and debug the code

An alternative solution is to build, run and debug the code as in the previous challenge. The re-worked assembly code looks like this: Next, we assemble the file with as, link it with ld and verify the result with file. Now we start debugging with gdb and set a breakpoint at the nop instruction. In case you are wondering about the prompt, I have GEF (GDB Enhanced Features) installed. Time to execute the program. GEF will automatically show us the status of the registers after the breakpoint is h

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm2]
└─$ as -g --gstabs --32 -o asm2.o test_wrapper.s

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm2]
└─$ ld -m elf_i386 -o asm2 asm2.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm2]
└─$ file asm2
asm2: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), statically linked, not stripped
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm2, @function

    Asm2:
        push   %ebp
        mov    %ebp, %esp
        sub    %esp, 0x10
        mov    %eax, DWORD PTR [%ebp+0xc]
        mov    DWORD PTR [%ebp-0x4], %eax
        mov    %eax, DWORD PTR [%ebp+0x8]
        mov    DWORD PTR [%ebp-0x8], %eax
        jmp    case_31
        
    case_20:
        add    DWORD PTR [%ebp-0x4], 0x1
        add    DWORD PTR [%ebp-0x8], 0xaf
        
    case_31:
        cmp    DWORD PTR [%ebp-0x8], 0xa3d3
        jle    case_20
        mov    %eax, DWORD PTR [%ebp-0x4]
        leave  
        ret    

    _start:
        push   0x15
        push   0xC
        call   Asm2
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x105     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcff8  →  0x0000000c ("
                                     "?)
$ebp   : 0x0       
$esi   : 0x0       
$edi   : 0x0       
$eip   : 0x08049036  →   nop 
$eflags

### analysis: Build, run and debug the code (command 2)

An alternative solution is to build, run and debug the code as in the previous challenge. The re-worked assembly code looks like this: Next, we assemble the file with as, link it with ld and verify the result with file. Now we start debugging with gdb and set a breakpoint at the nop instruction. In case you are wondering about the prompt, I have GEF (GDB Enhanced Features) installed. Time to execute the program. GEF will automatically show us the status of the registers after the breakpoint is h

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2019/Reverse_Engineering/Asm2]
└─$ gdb -q ./asm2
GEF for linux ready, type `gef' to start, `gef config' to configure
88 commands loaded and 5 functions added for GDB 13.2 in 0.00ms using Python engine 3.11
Reading symbols from ./asm2...
gef➤  disas _start
Dump of assembler code for function _start:
   0x0804902d :     push   0x15
   0x0804902f :     push   0xc
   0x08049031 :     call   0x8049000 
   0x08049036 :     nop
End of assembler dump.
gef➤  break *0x08049036
Breakpoint 1 at 0x8049036: file test_wrapper.s, line 32.
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm2, @function

    Asm2:
        push   %ebp
        mov    %ebp, %esp
        sub    %esp, 0x10
        mov    %eax, DWORD PTR [%ebp+0xc]
        mov    DWORD PTR [%ebp-0x4], %eax
        mov    %eax, DWORD PTR [%ebp+0x8]
        mov    DWORD PTR [%ebp-0x8], %eax
        jmp    case_31
        
    case_20:
        add    DWORD PTR [%ebp-0x4], 0x1
        add    DWORD PTR [%ebp-0x8], 0xaf
        
    case_31:
        cmp    DWORD PTR [%ebp-0x8], 0xa3d3
        jle    case_20
        mov    %eax, DWORD PTR [%ebp-0x4]
        leave  
        ret    

    _start:
        push   0x15
        push   0xC
        call   Asm2
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x105     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcff8  →  0x0000000c ("
                                     "?)
$ebp   : 0x0       
$esi   : 0x0       
$edi   : 0x0       
$eip   : 0x08049036  →   nop 
$eflags

### analysis: Build, run and debug the code (command 3)

An alternative solution is to build, run and debug the code as in the previous challenge. The re-worked assembly code looks like this: Next, we assemble the file with as, link it with ld and verify the result with file. Now we start debugging with gdb and set a breakpoint at the nop instruction. In case you are wondering about the prompt, I have GEF (GDB Enhanced Features) installed. Time to execute the program. GEF will automatically show us the status of the registers after the breakpoint is h

```bash
gef➤  run
```

**Expected:** .text 
    .code32
    .intel_syntax
    .globl _start
    .type Asm2, @function

    Asm2:
        push   %ebp
        mov    %ebp, %esp
        sub    %esp, 0x10
        mov    %eax, DWORD PTR [%ebp+0xc]
        mov    DWORD PTR [%ebp-0x4], %eax
        mov    %eax, DWORD PTR [%ebp+0x8]
        mov    DWORD PTR [%ebp-0x8], %eax
        jmp    case_31
        
    case_20:
        add    DWORD PTR [%ebp-0x4], 0x1
        add    DWORD PTR [%ebp-0x8], 0xaf
        
    case_31:
        cmp    DWORD PTR [%ebp-0x8], 0xa3d3
        jle    case_20
        mov    %eax, DWORD PTR [%ebp-0x4]
        leave  
        ret    

    _start:
        push   0x15
        push   0xC
        call   Asm2
        nop
...
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$eax   : 0x105     
$ebx   : 0x0       
$ecx   : 0x0       
$edx   : 0x0       
$esp   : 0xffffcff8  →  0x0000000c ("
                                     "?)
$ebp   : 0x0       
$esi   : 0x0       
$edi   : 0x0       
$eip   : 0x08049036  →   nop 
$eflags

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2019/Reverse_Engineering/asm2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2019/Reverse_Engineering/asm2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
