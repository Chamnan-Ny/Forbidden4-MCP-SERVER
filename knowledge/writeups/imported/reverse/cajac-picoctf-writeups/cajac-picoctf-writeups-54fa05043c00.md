# ARMssembly 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC367C1D7DC8EE72`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/ARMssembly_3.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/106

## Concept

Challenge link: https://learn.cylabacademy.org/library/106

## Objective

Reproduce the documented solution for ARMssembly 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/106

**Expected:** Level: Hard
Points: 130
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN MCGUIRE

Description:
What integer does this program print with argument 2541039191? 

File: chall_3.S

Flag format: <REDACTED_FLAG> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED_FLAG>)

Hints:
1. beep boop beep boop...

### exploitation: Solution

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_3]
└─$ aarch64-linux-gnu-as -o chall_3.o chall_3.S

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_3]
└─$ aarch64-linux-gnu-gcc -static -o chall_3 chall_3.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_3]
└─$ file chall_3
chall_3: ELF 64-bit LSB executable, ARM aarch64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=c5d10c1814cd2f51e391be70fdefc0aedda780b6, for GNU/Linux 3.7.0, not stripped
```

### exploitation: Solution (command 2)

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_3]
└─$ ./chall_3 2541039191
Result: 57
```

### exploitation: Solution (command 3)

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_3]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> hex(57)
'0x39'
>>> exit()
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/183

**Expected:** Level: Hard
Points: 170
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: DYLAN MCGUIRE

Description:
What integer does this program print with argument 2907278761? 

File: chall_4.S 

Flag format: <REDACTED_FLAG> -> (hex, lowercase, no 0x, and 32 bits. ex. 5614267 would be <REDACTED_FLAG>)

Hints:
1. Switching things up

### exploitation: Solution

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_4]
└─$ aarch64-linux-gnu-as -o chall_4.o chall_4.S

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_4]
└─$ aarch64-linux-gnu-gcc -static -o chall_4 chall_4.o

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_4]
└─$ file chall_4
chall_4: ELF 64-bit LSB executable, ARM aarch64, version 1 (GNU/Linux), statically linked, BuildID[sha1]=dd6c8b64674faca69b26b7018cb23f3085e7fcb9, for GNU/Linux 3.7.0, not stripped
```

### exploitation: Solution (command 2)

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_4]
└─$ ./chall_4 2907278761
Result: 2907278876
```

### exploitation: Solution (command 3)

As in the previous challenges, we compile the assembly code and then emulate the program to find out what the answer is. First we need to install a cross compiler to compile on a non-ARM machine such as Intel x64. We do that with sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu. Then we assemble and link Next, we need QEMU to emulate the execution environment. We install it with sudo apt install qemu-user qemu-user-static. Then we can just run the program. In one of the previous

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/ARMssembly_4]
└─$ python
Python 3.11.4 (main, Jun  7 2023, 10:13:09) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> hex(2907278876)
'0xad498e1c'
>>> exit()
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/ARMssembly_3.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_3.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/ARMssembly_4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
