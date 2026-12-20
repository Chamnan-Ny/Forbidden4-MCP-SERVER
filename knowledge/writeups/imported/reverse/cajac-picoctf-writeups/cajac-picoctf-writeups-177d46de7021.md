# ARMssembly 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68905E7883BB5034`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/ARMssembly_1.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/111

## Concept

In case you need a little ARM refresher, see the first ARMssembly challenge. Let's start with analysing the main function The logic all happens in the func1 function Compared to the previous challenges we have: A new register WZR that always reads as 0 A new instruction BCC Branch on Carry Clear The position sp+24 acts as an accumulator increasing the result by 3 for each round. The position sp+28 is a counter. The end result is arg1 * 3. Remember to convert the flag to hex before submitting the flag. For additional information, please see the references below.

## Objective

Reproduce the documented solution for ARMssembly 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution #1 - Compile, emulate the program and brute force
- Solution #1 - Compile, emulate the program and brute force (command 2)
- Solution #1 - Compile, emulate the program and brute force (command 3)
- Solution #2 - Manual analysis

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/111

**Expected:** Level: Medium
Points: 70
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: PRANAY GARG

Description:
For what argument does this program print `win` with variables 79, 7 and 3? 

File: chall_1.S 

Flag format: <REDACTED_FLAG> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED_FLAG>)

Hints:
1. Shifts

### exploitation: Solution #1 - Compile, emulate the program and brute force

To some extent, the easiest way to solve this challenge is to compile the code and then emulate the program to find out what the answer is by brute force. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. W

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ aarch64-linux-gnu-as -o chall_1.o chall_1.S

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ aarch64-linux-gnu-gcc -static -o chall_1 chall_1.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ file chall_1
chall_1: ELF 64-bit LSB executable, ARM aarch64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=f83ed15a5dc86e4eee97dd9789a8f660009dae4d, for GNU/Linux 3.7.0, not stripped
```

### exploitation: Solution #1 - Compile, emulate the program and brute force (command 2)

To some extent, the easiest way to solve this challenge is to compile the code and then emulate the program to find out what the answer is by brute force. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. W

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ ./chall_1 1
You Lose :(

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ ./chall_1 2
You Lose :(
```

### exploitation: Solution #1 - Compile, emulate the program and brute force (command 3)

To some extent, the easiest way to solve this challenge is to compile the code and then emulate the program to find out what the answer is by brute force. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. W

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_1]
└─$ for i in {0..10000}; do echo -n "$i "; ./chall_1 $i; done | grep win
3370 You win!
```

### exploitation: Solution #2 - Manual analysis

In case you need a little ARM refresher, see the previous challenge. Let's start with the main function To get a winning result the return value of the func function needs to be zero. The logic all happens in the func function Compared to the previous challenge we have two new instructions: LSL - Logical Shift Left SDIV - Signed Divide In order for w0 to be 0, 3370 - arg1 needs to be zero and arg1 needs to be 3370. Remember to convert the flag to hex before submitting the flag. For additional in

**Expected:** .LC0:
    .string "You win!"
    .align  3
.LC1:
    .string "You Lose :("
    .text
    .align  2
    .global main
    .type   main, %function
main:
    stp x29, x30, [sp, -48]!
    add x29, sp, 0
    str w0, [x29, 28]
    str x1, [x29, 16]
    ldr x0, [x29, 16]
    add x0, x0, 8               # Point to arg1 on stack
    ldr x0, [x0]                # x0 = arg1
    bl  atoi                    # Call atoi (convert arg1 to int)
    str w0, [x29, 44]           # Store the result on the stack
    ldr w0, [x29, 44]           # Load it back (prepare for function call)
    bl  func                    # Call func
    cmp w0, 0                   # Check result of function call
    bne .L4                     # Non-zero result?, branch to .L4
    adrp    x0, .LC0
    add x0, x0, :lo12:.LC0
    bl  puts                    # Print the winning result
    b   .L6
.L4:
    adrp    x0, .LC1
    add x0, x0, :lo12:.LC1
    bl  puts                    # Print the losing result
.L6:
    nop
    ldp x29, 
...
func:
    sub sp, sp, #32             # Allocate space on the stack
    str w0, [sp, 12]            # arg1
    mov w0, 79                  # w0 = 79
    str w0, [sp, 16]            # *(sp+16) = w

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/150

**Expected:** Level: Hard
Points: 90
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN MCGUIRE

Description:
What integer does this program print with argument 4189673334? 

File: chall_2.S 

Flag format: <REDACTED_FLAG> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED_FLAG>)

Hints:
1. Loops

### exploitation: Solution #1 - Compile, emulate the program and brute force

One way to solve this challenge is to compile the assembly code and then emulate the program to find out what the answer is. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt ins

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_2]
└─$ aarch64-linux-gnu-as -o chall_2.o chall_2.S

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_2]
└─$ aarch64-linux-gnu-gcc -static -o chall_2 chall_2.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_2]
└─$ file chall_2
chall_2: ELF 64-bit LSB executable, ARM aarch64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=2257f29c20690e75868b2112f674b5f49a65e78f, for GNU/Linux 3.7.0, not stripped
```

### exploitation: Solution #1 - Compile, emulate the program and brute force (command 2)

One way to solve this challenge is to compile the assembly code and then emulate the program to find out what the answer is. This doesn't require any knowledge of ARM assembly at all. So let's start with that. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt ins

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_2]
└─$ ./chall_2 4189673334
Result: 3979085410
```

### exploitation: Solution #2 - Manual analysis

In case you need a little ARM refresher, see the first ARMssembly challenge. Let's start with analysing the main function The logic all happens in the func1 function Compared to the previous challenges we have: A new register WZR that always reads as 0 A new instruction BCC Branch on Carry Clear The position sp+24 acts as an accumulator increasing the result by 3 for each round. The position sp+28 is a counter. The end result is arg1 * 3. Remember to convert the flag to hex before submitting the

**Expected:** .LC0:
    .string "Result: %ld\n"
    .text
    .align  2
    .global main
    .type   main, %function
main:
    stp x29, x30, [sp, -48]!
    add x29, sp, 0
    str w0, [x29, 28]
    str x1, [x29, 16]
    ldr x0, [x29, 16]
    add x0, x0, 8               # Point to arg1 on stack
    ldr x0, [x0]                # x0 = arg1
    bl  atoi                    # Call atoi (convert arg1 to int)
    bl  func1                   # Call func1
    str w0, [x29, 44]           # Store the result on the stack
    adrp x0, .LC0
    add x0, x0, :lo12:.LC0
    ldr w1, [x29, 44]           # Get the result from func1 from the stack
    bl  printf                  # Print the result
    nop
    ldp x29, x30, [sp], 48      # Restore stack pointer
    ret
    .size   main, .-main
    .ident  "GCC: (Ubuntu/Linaro 7.5.0-3ubuntu1~18.04) 7.5.0"
    .section    .note.GNU-stack,"",@progbits
...
func1:
    sub sp, sp, #32             # Allocate space on the stack
    str w0, [sp, 12]            # Store arg1 on stack at *(sp+12)
    str wzr, [sp, 24]           # Store 0 on stack at *(sp+24)
    str wzr, [sp, 28]           # Store 0 on stack at *(sp+28)
    b   .L2                     # Branch to .L2
.L3:
    ldr

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/ARMssembly_1.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_1.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
