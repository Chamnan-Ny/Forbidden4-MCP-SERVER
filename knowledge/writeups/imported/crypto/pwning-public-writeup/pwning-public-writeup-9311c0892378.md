# 32world

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C26D1A81757302D6`
> Repository: pwning/public-writeup
> Original path: hitcon2018/32world/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/32world/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Hitcon 2018
**Difficulty:** 

## Description

As the name implies, the service is a x86-64 Linux binary that runs your shellcode after switching to the 32-bit capability segment. The challenge is non-trivial because the service uses a seccomp filter to prevent any system call that originates from code within the first 4GB of memory (e.g. if ($ip >> 32) == 0, block syscall). Using david942j's seccomp-tools, we can disassemble the bpf filter: And with objdump we disassemble the stub that is prepended to your shellcode: The code zeroes all of the registers and switches to a new stack that is also zeroed. Then it pushes the x86 compatibility segment and 32-bit eip on to the stack, followed by a retf. After this point, we will be executing o

## Concept

As the name implies, the service is a x86-64 Linux binary that runs your shellcode after switching to the 32-bit capability segment. The challenge is non-trivial because the service uses a seccomp filter to prevent any system call that originates from code within the first 4GB of memory (e.g. if ($ip >> 32) == 0, block syscall). Using david942j's seccomp-tools, we can disassemble the bpf filter: And with objdump we disassemble the stub that is prepended to your shellcode: The code zeroes all of the registers and switches to a new stack that is also zeroed. Then it pushes the x86 compatibility segment and 32-bit eip on to the stack, followed by a retf. After this point, we will be executing o

## Objective

Reproduce the documented solution for 32world and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 32world
- 32world (command 2)
- 32world (command 3)

## Tools

gdb, objdump

## Phases

### analysis: 32world

As the name implies, the service is a x86-64 Linux binary that runs your shellcode after switching to the 32-bit capability segment. The challenge is non-trivial because the service uses a seccomp filter to prevent any system call that originates from code within the first 4GB of memory (e.g. if ($ip >> 32) == 0, block syscall). Using david942j's seccomp-tools, we can disassemble the bpf filter: And with objdump we disassemble the stub that is prepended to your shellcode: The code zeroes all of

Documented artifact:
line  CODE  JT   JF      K
=================================
 0000: 0x20 0x00 0x00 0x0000000c  A = instruction_pointer >> 32
 0001: 0x15 0x00 0x01 0x00000000  if (A != 0x0) goto 0003
 0002: 0x06 0x00 0x00 0x00000000  return KILL
 0003: 0x06 0x00 0x00 0x7fff0000  return ALLOW

**Expected:** gives us a shell.

### analysis: 32world (command 2)

As the name implies, the service is a x86-64 Linux binary that runs your shellcode after switching to the 32-bit capability segment. The challenge is non-trivial because the service uses a seccomp filter to prevent any system call that originates from code within the first 4GB of memory (e.g. if ($ip >> 32) == 0, block syscall). Using david942j's seccomp-tools, we can disassemble the bpf filter: And with objdump we disassemble the stub that is prepended to your shellcode: The code zeroes all of

Documented artifact:
0:   eb 42                   jmp    0x44
   2:   5e                      pop    rsi
   3:   48 31 c0                xor    rax,rax
   6:   48 31 db                xor    rbx,rbx
   9:   48 31 c9                xor    rcx,rcx
   c:   48 31 d2                xor    rdx,rdx
   f:   48 31 ed                xor    rbp,rbp
  12:   4d 31 c0                xor    r8,r8
  15:   4d 31 c9                xor    r9,r9
  18:   4d 31 d2                xor    r10,r10
  1b:   4d 31 db                xor    r11,r11
  1e:   4d 31 e4                xor    r12,r12
  21:   4d 31 ed                xor    r13,r13
  24:   4d 31 f6                xor    r14,r14
  27:   4d 31 ff                xor    r15,r15
  2a:   48 31 e4                xor    rsp,rsp
  2d:   48 89 fc                mov    rsp,rdi
  30:   48 31 ff                xor    rdi,rdi
  33:   67 c7 44 24 04 23 00    mov    DWORD PTR [esp+0x4],0x23
  3a:   00 00
  3c:   67 89 34 24             mov    DWORD PTR [esp],esi
  40:   4

**Expected:** gives us a shell.

### analysis: 32world (command 3)

As the name implies, the service is a x86-64 Linux binary that runs your shellcode after switching to the 32-bit capability segment. The challenge is non-trivial because the service uses a seccomp filter to prevent any system call that originates from code within the first 4GB of memory (e.g. if ($ip >> 32) == 0, block syscall). Using david942j's seccomp-tools, we can disassemble the bpf filter: And with objdump we disassemble the stub that is prepended to your shellcode: The code zeroes all of

Documented artifact:
push 0x33
  call do_retf
  ... # 64-bit code here
do_retf:
  retf

**Expected:** gives us a shell.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2018/32world/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2018/32world/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
