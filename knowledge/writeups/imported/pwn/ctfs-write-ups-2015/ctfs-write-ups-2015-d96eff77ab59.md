# VolgaCTF Quals CTF 2015: bash

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC31FB51647B9E71`
> Repository: ctfs/write-ups-2015
> Original path: volgactf-quals-2015/pwn/bash/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/pwn/bash/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Volgactf Quals 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for VolgaCTF Quals CTF 2015: bash and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, python, gdb, strings, file, radare2

## Phases

### analysis: Meta

Keywords: Bash Blacklist Evasion Command Injection ci File Descriptor Redirection We are given a x86-64bit non-stripped ELF for Linux: Running it: Let's give it a port: Ok looks like it does something, maybe it listen on this port? nc to it to find out: So we can input commands and some seems to be blacklisted. Listing the functions using radare2 yields several functions: Between frame_dummy and the first function beginning with are the non-imported functions that have been defined for this chal

```bash
file tiny_bash
tiny_bash: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=579021b3f75dc0c9734d4f1f408e5669b6a97d48, not stripped
```

**Expected:** [0x00400ba0]> afl | sort -k1 | column -t
0x004009b8  26   3   sym._init
[...]
0x00400b90  16   2   sym.imp.socket
0x00400ba0  42   1   entry0
0x00400bd0  48   4   sym.deregister_tm_clones
0x00400c00  64   4   sym.register_tm_clones
0x00400c40  28   3   sym.__do_global_dtors_aux
0x00400c60  45   4   sym.frame_dummy
0x00400c8d  50   5   sym.reap_exited_processes
0x00400cbf  51   1   sym.sock_send
0x00400cf2  80   7   sym.check_command
0x00400d42  361  11  sym.process_connection
0x00400eab  798  19  sym.main
0x004011d0  101  4   sym.__libc_csu_init
[...]
...
Starting program: /home/vbox/pwn/tasks/volgactf/bash/tiny_bash 6666
Accepted connection from 127.0.0.1
[New process 2879]
User request: ls

[Switching to process 2879]
[----------------------------------registers-----------------------------------]
RAX: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBX: 0x0 
RCX: 0x11 
RDX: 0x7ffff7dd59e0 --> 0x0 
RSI: 0x7fffffee 
RDI: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBP: 0x7fffffffe270 --> 0x7fffffffe2e0 --> 0x7fffffffe400 --> 0x0 
RSP: 0x7fffffffe250 --> 0x4 
RIP: 0x400cfe (:      mov    QWORD PTR [rbp-0x8],0x602140)
R8 : 0x0 
R9 : 0x0 
R10: 0x7ffff7dd26a0 --> 0x0 
R11: 0x246 
R12: 0

### analysis: Meta (command 2)

Keywords: Bash Blacklist Evasion Command Injection ci File Descriptor Redirection We are given a x86-64bit non-stripped ELF for Linux: Running it: Let's give it a port: Ok looks like it does something, maybe it listen on this port? nc to it to find out: So we can input commands and some seems to be blacklisted. Listing the functions using radare2 yields several functions: Between frame_dummy and the first function beginning with are the non-imported functions that have been defined for this chal

```bash
./tiny_bash
Usage: bash port
```

**Expected:** [0x00400ba0]> afl | sort -k1 | column -t
0x004009b8  26   3   sym._init
[...]
0x00400b90  16   2   sym.imp.socket
0x00400ba0  42   1   entry0
0x00400bd0  48   4   sym.deregister_tm_clones
0x00400c00  64   4   sym.register_tm_clones
0x00400c40  28   3   sym.__do_global_dtors_aux
0x00400c60  45   4   sym.frame_dummy
0x00400c8d  50   5   sym.reap_exited_processes
0x00400cbf  51   1   sym.sock_send
0x00400cf2  80   7   sym.check_command
0x00400d42  361  11  sym.process_connection
0x00400eab  798  19  sym.main
0x004011d0  101  4   sym.__libc_csu_init
[...]
...
Starting program: /home/vbox/pwn/tasks/volgactf/bash/tiny_bash 6666
Accepted connection from 127.0.0.1
[New process 2879]
User request: ls

[Switching to process 2879]
[----------------------------------registers-----------------------------------]
RAX: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBX: 0x0 
RCX: 0x11 
RDX: 0x7ffff7dd59e0 --> 0x0 
RSI: 0x7fffffee 
RDI: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBP: 0x7fffffffe270 --> 0x7fffffffe2e0 --> 0x7fffffffe400 --> 0x0 
RSP: 0x7fffffffe250 --> 0x4 
RIP: 0x400cfe (:      mov    QWORD PTR [rbp-0x8],0x602140)
R8 : 0x0 
R9 : 0x0 
R10: 0x7ffff7dd26a0 --> 0x0 
R11: 0x246 
R12: 0

### analysis: Meta (command 3)

Keywords: Bash Blacklist Evasion Command Injection ci File Descriptor Redirection We are given a x86-64bit non-stripped ELF for Linux: Running it: Let's give it a port: Ok looks like it does something, maybe it listen on this port? nc to it to find out: So we can input commands and some seems to be blacklisted. Listing the functions using radare2 yields several functions: Between frame_dummy and the first function beginning with are the non-imported functions that have been defined for this chal

```bash
./tiny_bash 6666
```

**Expected:** [0x00400ba0]> afl | sort -k1 | column -t
0x004009b8  26   3   sym._init
[...]
0x00400b90  16   2   sym.imp.socket
0x00400ba0  42   1   entry0
0x00400bd0  48   4   sym.deregister_tm_clones
0x00400c00  64   4   sym.register_tm_clones
0x00400c40  28   3   sym.__do_global_dtors_aux
0x00400c60  45   4   sym.frame_dummy
0x00400c8d  50   5   sym.reap_exited_processes
0x00400cbf  51   1   sym.sock_send
0x00400cf2  80   7   sym.check_command
0x00400d42  361  11  sym.process_connection
0x00400eab  798  19  sym.main
0x004011d0  101  4   sym.__libc_csu_init
[...]
...
Starting program: /home/vbox/pwn/tasks/volgactf/bash/tiny_bash 6666
Accepted connection from 127.0.0.1
[New process 2879]
User request: ls

[Switching to process 2879]
[----------------------------------registers-----------------------------------]
RAX: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBX: 0x0 
RCX: 0x11 
RDX: 0x7ffff7dd59e0 --> 0x0 
RSI: 0x7fffffee 
RDI: 0x7fffffffe2a0 --> 0xa736c ('ls\n')
RBP: 0x7fffffffe270 --> 0x7fffffffe2e0 --> 0x7fffffffe400 --> 0x0 
RSP: 0x7fffffffe250 --> 0x4 
RIP: 0x400cfe (:      mov    QWORD PTR [rbp-0x8],0x602140)
R8 : 0x0 
R9 : 0x0 
R10: 0x7ffff7dd26a0 --> 0x0 
R11: 0x246 
R12: 0

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `volgactf-quals-2015/pwn/bash/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/volgactf-quals-2015/pwn/bash/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
