# Forky

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B4358F16B56454A`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/Forky.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Forky.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

In this program, identify the last integer value that is passed as parameter to the function doNothing().

## Concept

In this program, identify the last integer value that is passed as parameter to the function doNothing().

## Objective

Reproduce the documented solution for Forky and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, gdb, file, ghidra, ltrace

## Phases

### exploitation: Solution:

Let's check the binary we've received: Doesn't do much. The Ghidra decompiler shows the following code: So this program recursively forks itself and calls doNothing. We need to identify last integer value that is passed as parameter to doNothing(). If this question isn't timing-dependent, I don't understand why. In any case, I started by trying to utilize GDB to provide the answer, with the following command: When fork is called in a program and a child process is created, GDB must choose which

```bash
root@kali:/media/sf_CTFs/pico/Forky# file ./vuln
./vuln: ELF 32-bit LSB pie executable Intel 80386, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=07ba8a5f157f85c5da80ebf5bd64b33cc60e98b6, not stripped
root@kali:/media/sf_CTFs/pico/Forky# ./vuln
root@kali:/media/sf_CTFs/pico/Forky#
```

**Expected:** root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited"
[pid 3877] +++ exited (status 0) +++
[pid 3881] +++ exited (status 0) +++
[pid 3880] +++ exited (status 0) +++
[pid 3882] +++ exited (status 0) +++
[pid 3879] +++ exited (status 0) +++
[pid 3883] +++ exited (status 0) +++
[pid 3884] +++ exited (status 0) +++
[pid 3886] +++ exited (status 0) +++
[pid 3887] +++ exited (status 0) +++
[pid 3888] +++ exited (status 0) +++
[pid 3891] +++ exited (status 0) +++
[pid 3890] +++ exited (status 0) +++
[pid 3889] +++ exited (status 0) +++
[pid 3885] +++ exited (status 0) +++
[pid 3878] +++ exited (status 0) +++
[pid 3892] +++ exited (status 0) +++
root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited" | wc -l
16

### exploitation: Solution: (command 2)

Let's check the binary we've received: Doesn't do much. The Ghidra decompiler shows the following code: So this program recursively forks itself and calls doNothing. We need to identify last integer value that is passed as parameter to doNothing(). If this question isn't timing-dependent, I don't understand why. In any case, I started by trying to utilize GDB to provide the answer, with the following command: When fork is called in a program and a child process is created, GDB must choose which

```c
undefined4 main(undefined1 param_1)
{
  int *piVar1;
  
  piVar1 = (int *)mmap((void *)0x0,4,3,0x21,-1,0);
  *piVar1 = 1000000000;
  fork();
  fork();
  fork();
  fork();
  *piVar1 = *piVar1 + 0x499602d2;
  doNothing(*piVar1);
  return 0;
}

void doNothing(undefined4 param_1)
{
  __x86.get_pc_thunk.ax();
  return;
}
```

**Expected:** root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited"
[pid 3877] +++ exited (status 0) +++
[pid 3881] +++ exited (status 0) +++
[pid 3880] +++ exited (status 0) +++
[pid 3882] +++ exited (status 0) +++
[pid 3879] +++ exited (status 0) +++
[pid 3883] +++ exited (status 0) +++
[pid 3884] +++ exited (status 0) +++
[pid 3886] +++ exited (status 0) +++
[pid 3887] +++ exited (status 0) +++
[pid 3888] +++ exited (status 0) +++
[pid 3891] +++ exited (status 0) +++
[pid 3890] +++ exited (status 0) +++
[pid 3889] +++ exited (status 0) +++
[pid 3885] +++ exited (status 0) +++
[pid 3878] +++ exited (status 0) +++
[pid 3892] +++ exited (status 0) +++
root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited" | wc -l
16

### exploitation: Solution: (command 3)

Let's check the binary we've received: Doesn't do much. The Ghidra decompiler shows the following code: So this program recursively forks itself and calls doNothing. We need to identify last integer value that is passed as parameter to doNothing(). If this question isn't timing-dependent, I don't understand why. In any case, I started by trying to utilize GDB to provide the answer, with the following command: When fork is called in a program and a child process is created, GDB must choose which

```bash
gdb ./vuln -ex 'set follow-fork-mode child' -ex 'dprintf *doNothing+19, "%d\n", $eax' -ex 'r' -ex 'q'
```

**Expected:** root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited"
[pid 3877] +++ exited (status 0) +++
[pid 3881] +++ exited (status 0) +++
[pid 3880] +++ exited (status 0) +++
[pid 3882] +++ exited (status 0) +++
[pid 3879] +++ exited (status 0) +++
[pid 3883] +++ exited (status 0) +++
[pid 3884] +++ exited (status 0) +++
[pid 3886] +++ exited (status 0) +++
[pid 3887] +++ exited (status 0) +++
[pid 3888] +++ exited (status 0) +++
[pid 3891] +++ exited (status 0) +++
[pid 3890] +++ exited (status 0) +++
[pid 3889] +++ exited (status 0) +++
[pid 3885] +++ exited (status 0) +++
[pid 3878] +++ exited (status 0) +++
[pid 3892] +++ exited (status 0) +++
root@kali:/media/sf_CTFs/pico/Forky# ltrace -f ./vuln 2>&1 | grep "+++ exited" | wc -l
16

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/Forky.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/Forky.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
