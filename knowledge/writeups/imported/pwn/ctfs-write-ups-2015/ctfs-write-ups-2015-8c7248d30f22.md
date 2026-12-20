# IceCTF 2015: ...What?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7370C136F409732`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/binary-exploitation/what/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/binary-exploitation/what/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for IceCTF 2015: ...What? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, gdb, strings, file, radare2, ltrace, strace

## Phases

### analysis: Meta

Keywords: Stack Overflow in iso99_scanf Check Evasion We are given a stripped 32bit ELF for i386 Linux: Running it: Neither strace -f ./what nor ltrace -f ./what tell us more about why the binary only returns IMPOSTOR!. So we analyze the binary in radare2: Decompiling main: We notice following: It checks if we provide two arguments: ausgeschnitzel and flugelfragen - Both pseudo-German words without any meaning It also checks if the environment variable AUTH is set It calls an unknown (stripped)

```bash
file what
what: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=2d9562c67216e855c9fcc76dab49e3ac7811770a, stripped
```

**Expected:** [0x08048460]> aa
[0x08048460]> afl | sort -k1 | column -t
0x080483e0  16   2  sym.imp.getegid
0x080483f0  16   2  sym.imp.fwrite
0x08048400  16   2  sym.imp.getenv
0x08048420  16   2  sym.imp.exit
0x08048430  16   2  sym.imp.__libc_start_main
0x08048440  16   2  sym.imp.__isoc99_sscanf
0x08048450  16   2  sym.imp.setresgid
0x08048460  34   1  entry0
0x0804869e  211  6  main
...
[0x08048460]> ps @ str.____________ 
%[^/]/%[^/]/

### analysis: Meta (command 2)

Keywords: Stack Overflow in iso99_scanf Check Evasion We are given a stripped 32bit ELF for i386 Linux: Running it: Neither strace -f ./what nor ltrace -f ./what tell us more about why the binary only returns IMPOSTOR!. So we analyze the binary in radare2: Decompiling main: We notice following: It checks if we provide two arguments: ausgeschnitzel and flugelfragen - Both pseudo-German words without any meaning It also checks if the environment variable AUTH is set It calls an unknown (stripped)

```bash
./what
IMPOSTOR!
```

**Expected:** [0x08048460]> aa
[0x08048460]> afl | sort -k1 | column -t
0x080483e0  16   2  sym.imp.getegid
0x080483f0  16   2  sym.imp.fwrite
0x08048400  16   2  sym.imp.getenv
0x08048420  16   2  sym.imp.exit
0x08048430  16   2  sym.imp.__libc_start_main
0x08048440  16   2  sym.imp.__isoc99_sscanf
0x08048450  16   2  sym.imp.setresgid
0x08048460  34   1  entry0
0x0804869e  211  6  main
...
[0x08048460]> ps @ str.____________ 
%[^/]/%[^/]/

### analysis: Meta (command 3)

Keywords: Stack Overflow in iso99_scanf Check Evasion We are given a stripped 32bit ELF for i386 Linux: Running it: Neither strace -f ./what nor ltrace -f ./what tell us more about why the binary only returns IMPOSTOR!. So we analyze the binary in radare2: Decompiling main: We notice following: It checks if we provide two arguments: ausgeschnitzel and flugelfragen - Both pseudo-German words without any meaning It also checks if the environment variable AUTH is set It calls an unknown (stripped)

```bash
AUTH='' ./what ausgeschnitzel flugelfragen
ERROR: Incorrect format, should be 'WHO/WHY/ !
```

**Expected:** [0x08048460]> aa
[0x08048460]> afl | sort -k1 | column -t
0x080483e0  16   2  sym.imp.getegid
0x080483f0  16   2  sym.imp.fwrite
0x08048400  16   2  sym.imp.getenv
0x08048420  16   2  sym.imp.exit
0x08048430  16   2  sym.imp.__libc_start_main
0x08048440  16   2  sym.imp.__isoc99_sscanf
0x08048450  16   2  sym.imp.setresgid
0x08048460  34   1  entry0
0x0804869e  211  6  main
...
[0x08048460]> ps @ str.____________ 
%[^/]/%[^/]/

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/binary-exploitation/what/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/binary-exploitation/what/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
