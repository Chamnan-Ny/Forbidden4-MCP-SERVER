# Defcamp CTF Qualifications 2015: password-encrypting-tool-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-531040B99211803D`
> Repository: ctfs/write-ups-2015
> Original path: dctf-2015/exploit/password-encrypting-tool-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/dctf-2015/exploit/password-encrypting-tool-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Dctf 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for Defcamp CTF Qualifications 2015: password-encrypting-tool-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, gdb, file, radare2

## Phases

### analysis: Meta

Vulnerability: Stack Overflow via gets Call hidden function We are given a stripped 32bit ELF for i386 Linux: Running it, we can provide a password as input, which then is encrypted and returned: Lets open it in radare2 and look at the functions available: Ok looks like we have some interesting imported functions that have been called: system, gets and printf. Our binary itself consists of two functions: fcn.080484fd and main. Decompiling main: Decompiling fcn.080484fd: Main just does fcn.080484

```bash
file e100
e100: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=4410355efef2e99ac54e4028dba1b3e40d055fee, stripped
```

**Expected:** [0x08048400]> aa
[0x08048400]> afl | sort -k1 | column -t
0x08048390  16   2  sym.imp.printf
0x080483a0  16   2  sym.imp.gets
0x080483b0  16   2  sym.imp.__stack_chk_fail
0x080483c0  16   2  sym.imp.system
0x080483e0  16   2  sym.imp.strlen
0x080483f0  16   2  sym.imp.__libc_start_main
0x08048400  34   1  entry0
0x080484fd  167  9  fcn.080484fd
0x080485a4  28   1  main

### analysis: Meta (command 2)

Vulnerability: Stack Overflow via gets Call hidden function We are given a stripped 32bit ELF for i386 Linux: Running it, we can provide a password as input, which then is encrypted and returned: Lets open it in radare2 and look at the functions available: Ok looks like we have some interesting imported functions that have been called: system, gets and printf. Our binary itself consists of two functions: fcn.080484fd and main. Decompiling main: Decompiling fcn.080484fd: Main just does fcn.080484

```bash
./e100
Enter password: <REDACTED_SECRET>
Your new secure password is: ?????
```

**Expected:** [0x08048400]> aa
[0x08048400]> afl | sort -k1 | column -t
0x08048390  16   2  sym.imp.printf
0x080483a0  16   2  sym.imp.gets
0x080483b0  16   2  sym.imp.__stack_chk_fail
0x080483c0  16   2  sym.imp.system
0x080483e0  16   2  sym.imp.strlen
0x080483f0  16   2  sym.imp.__libc_start_main
0x08048400  34   1  entry0
0x080484fd  167  9  fcn.080484fd
0x080485a4  28   1  main

### analysis: Meta (command 3)

Vulnerability: Stack Overflow via gets Call hidden function We are given a stripped 32bit ELF for i386 Linux: Running it, we can provide a password as input, which then is encrypted and returned: Lets open it in radare2 and look at the functions available: Ok looks like we have some interesting imported functions that have been called: system, gets and printf. Our binary itself consists of two functions: fcn.080484fd and main. Decompiling main: Decompiling fcn.080484fd: Main just does fcn.080484

```bash
python -c 'print "A"*0x100' > in
gdb-peda$ r < in
[...]
Stopped reason: SIGSEGV
0xf7e43542 in getenv () from /lib32/libc.so.6
gdb-peda$ bt
#0  0xf7e43542 in getenv () from /lib32/libc.so.6
#1  0xf7e7918b in ?? () from /lib32/libc.so.6
#2  0xf7f0a3cb in __fortify_fail () from /lib32/libc.so.6
#3  0xf7f0a35a in __stack_chk_fail () from /lib32/libc.so.6
#4  0x0804859e in ?? ()
#5  0x41414141 in ?? ()
[...]
```

**Expected:** [0x08048400]> aa
[0x08048400]> afl | sort -k1 | column -t
0x08048390  16   2  sym.imp.printf
0x080483a0  16   2  sym.imp.gets
0x080483b0  16   2  sym.imp.__stack_chk_fail
0x080483c0  16   2  sym.imp.system
0x080483e0  16   2  sym.imp.strlen
0x080483f0  16   2  sym.imp.__libc_start_main
0x08048400  34   1  entry0
0x080484fd  167  9  fcn.080484fd
0x080485a4  28   1  main

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `dctf-2015/exploit/password-encrypting-tool-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/dctf-2015/exploit/password-encrypting-tool-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
