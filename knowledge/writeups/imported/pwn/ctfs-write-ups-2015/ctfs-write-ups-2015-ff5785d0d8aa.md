# UIU CTF 2015: unoriginal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46568BBA7B2BDF06`
> Repository: ctfs/write-ups-2015
> Original path: uiuctf-2015/pwn/unoriginal/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/uiuctf-2015/pwn/unoriginal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Uiuctf 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for UIU CTF 2015: unoriginal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, gdb, checksec, file, ltrace, strace

## Phases

### analysis: Meta

Stack Buffer Overflow sbo, jump to register We are given a i386 32bit non-stripped ELF for Linux: Running it: We can provide input after the initial banner Hack the Planet!. checksec: Everything is turned off - so we can e.g. provide shellcode to the stack to be executed! Good news (for us)! Let's try to provide some more input and check for a Stack Buffer Overflow: Bingo! Let's have a closer look with ltrace: Ok looks like the binary reads 256 bytes from our input with read. Let's create a patt

```bash
file unoriginal
unoriginal: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=05553bc7eda7c492d2a2fead35eccc12d746fff7, not stripped
```

**Expected:** $ p -c 'print "A"*0x500' | ltrace -s 256 -f ./unoriginal 2> /tmp/out
Hack the Planet!
$ cat /tmp/out 
[pid 2387] __libc_start_main(0x8048449, 1, 0xffc026a4, 0x8048480 
[pid 2387] puts("Hack the Planet!")                                                                                                                                                                                           = 17
[pid 2387] read(0, "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"..., 256) = 256
[pid 2387] --- SIGSEGV (Segmentation fault) ---
[pid 2387] +++ killed by SIGSEGV +++
...
$ p -c 'import sys; sys.stdout.write("A"*17+"BBBB")'                                                                                                                                                                                                                                                                                                                 
AAAAAAAAAAAAAAAAABBBB$ p -c 'import sys; sys.stdo

### analysis: Meta (command 2)

Stack Buffer Overflow sbo, jump to register We are given a i386 32bit non-stripped ELF for Linux: Running it: We can provide input after the initial banner Hack the Planet!. checksec: Everything is turned off - so we can e.g. provide shellcode to the stack to be executed! Good news (for us)! Let's try to provide some more input and check for a Stack Buffer Overflow: Bingo! Let's have a closer look with ltrace: Ok looks like the binary reads 256 bytes from our input with read. Let's create a patt

```bash
./unoriginal
Hack the Planet!
hello?
```

**Expected:** $ p -c 'print "A"*0x500' | ltrace -s 256 -f ./unoriginal 2> /tmp/out
Hack the Planet!
$ cat /tmp/out 
[pid 2387] __libc_start_main(0x8048449, 1, 0xffc026a4, 0x8048480 
[pid 2387] puts("Hack the Planet!")                                                                                                                                                                                           = 17
[pid 2387] read(0, "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"..., 256) = 256
[pid 2387] --- SIGSEGV (Segmentation fault) ---
[pid 2387] +++ killed by SIGSEGV +++
...
$ p -c 'import sys; sys.stdout.write("A"*17+"BBBB")'                                                                                                                                                                                                                                                                                                                 
AAAAAAAAAAAAAAAAABBBB$ p -c 'import sys; sys.stdo

### analysis: Meta (command 3)

Stack Buffer Overflow sbo, jump to register We are given a i386 32bit non-stripped ELF for Linux: Running it: We can provide input after the initial banner Hack the Planet!. checksec: Everything is turned off - so we can e.g. provide shellcode to the stack to be executed! Good news (for us)! Let's try to provide some more input and check for a Stack Buffer Overflow: Bingo! Let's have a closer look with ltrace: Ok looks like the binary reads 256 bytes from our input with read. Let's create a patt

```bash
gdb-peda$ checksec
CANARY    : disabled
FORTIFY   : disabled
NX        : disabled
PIE       : disabled
RELRO     : disabled
```

**Expected:** $ p -c 'print "A"*0x500' | ltrace -s 256 -f ./unoriginal 2> /tmp/out
Hack the Planet!
$ cat /tmp/out 
[pid 2387] __libc_start_main(0x8048449, 1, 0xffc026a4, 0x8048480 
[pid 2387] puts("Hack the Planet!")                                                                                                                                                                                           = 17
[pid 2387] read(0, "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"..., 256) = 256
[pid 2387] --- SIGSEGV (Segmentation fault) ---
[pid 2387] +++ killed by SIGSEGV +++
...
$ p -c 'import sys; sys.stdout.write("A"*17+"BBBB")'                                                                                                                                                                                                                                                                                                                 
AAAAAAAAAAAAAAAAABBBB$ p -c 'import sys; sys.stdo

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `uiuctf-2015/pwn/unoriginal/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/uiuctf-2015/pwn/unoriginal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
