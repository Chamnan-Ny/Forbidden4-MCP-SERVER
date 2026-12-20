# TinyPwn AsisCTF Quals 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C7E87045D25CB3A`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/asis-ctf-2018-quals/TinyPwn/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/TinyPwn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for TinyPwn AsisCTF Quals 2018.

## Concept

Public 2018 write-up for TinyPwn AsisCTF Quals 2018.

## Objective

Reproduce the documented solution for TinyPwn AsisCTF Quals 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pwntools, objdump, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
TinyPwn:     file format elf64-x86-64

Disassembly of section .text:

00000000004000b0 :
  4000b0:       48 31 c0                xor    %rax,%rax
  4000b3:       48 31 db                xor    %rbx,%rbx
  4000b6:       48 31 c9                xor    %rcx,%rcx
  4000b9:       48 31 d2                xor    %rdx,%rdx
  4000bc:       48 31 ff                xor    %rdi,%rdi
  4000bf:       48 31 f6                xor    %rsi,%rsi
  4000c2:       4d 31 c0                xor    %r8,%r8
  4000c5:       4d 31 c9                xor    %r9,%r9
  4000c8:       4d 31 d2                xor    %r10,%r10
  4000cb:       4d 31 db                xor    %r11,%r11
  4000ce:       4d 31 e4                xor    %r12,%r12
  4000d1:       4d 31 ed                xor    %r13,%r13
  4000d4:       4d 31 f6                xor    %r14,%r14
  4000d7:       4d 31 ff                xor    %r15,%r15
  4000da:       48 31 ed                xor    %rbp,%rbp
  4000dd:       e8 10 00 00 00          callq  0x4000f2
  4000e2:       b8 3c 00 00 00          mov    $0x3c,%eax
  4000e7:       48 31 ff                xor    %rdi,%rdi
  4000ea:       48 31 f6                xor    %rsi,%rsi
  4000ed:       48 31 d2

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
We don't have much at our disposal, so my idea was syscall. Looking at the list of syscalls here: ```http://blog.rchapman.org/posts/Linux_System_Call_Table_for_x86_64/``` we see that sys_execve is 0x3b. However, we don't have a pop rax gadget! :(

To get around this, we have to realize that the read syscall sets rax to be the length of the bytes read. However it requires 0x128 bytes to reach the ret address, and 0x128 > 0x3b. So we use stub_execveat instead, with opcode 0x142. For this syscall, rsi is the pointer to the execve file name, which is conveniently our buffer. Debugging this, we also find that we need to zero our rdx, otherwise it would crash, which we have a gadget for at 0x4000ed.

Final attack plan:
1) Make our input string start with /bin/sh\x00
2) Make our input string length 0x142
3) Zero out rdx
4) Syscall and get shell

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/asis-ctf-2018-quals/TinyPwn/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/TinyPwn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
