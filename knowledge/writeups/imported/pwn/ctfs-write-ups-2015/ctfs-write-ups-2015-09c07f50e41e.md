# CSAW QUALS 2015: precision-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43127C090E8FAC54`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/pwn/precision-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/pwn/precision-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by polym This writeup is loosely based on following writeups:

## Concept

by polym This writeup is loosely based on following writeups:

## Objective

Reproduce the documented solution for CSAW QUALS 2015: precision-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, python, pwntools, gdb, file, radare2

## Phases

### analysis: Meta

Vulnerability: Stack Overflow via isoc99_scanf Self-made canary We are given an 32 bit ELF for Linux i386: Running it: Sweet, a stack address! We can provide input to the binary, lets test it for a stack overflow vulnerability: So it looks like we did trigger something else. Our next step is looking at the available functions in radare2: Looks like the binary consists of only main. NOTE: imp are imported functions from a library and between sym.libc_csu_init and sym.frame_dummy there is only one

```bash
file precision_a8f6f0590c177948fe06c76a1831e650
precision_a8f6f0590c177948fe06c76a1831e650: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=929fc6f283d6f6c3c039ee19bc846e927103ebcd, not stripped
```

### analysis: Meta (command 2)

Vulnerability: Stack Overflow via isoc99_scanf Self-made canary We are given an 32 bit ELF for Linux i386: Running it: Sweet, a stack address! We can provide input to the binary, lets test it for a stack overflow vulnerability: So it looks like we did trigger something else. Our next step is looking at the available functions in radare2: Looks like the binary consists of only main. NOTE: imp are imported functions from a library and between sym.libc_csu_init and sym.frame_dummy there is only one

```bash
./precision_a8f6f0590c177948fe06c76a1831e650
Buff: 0xff801988
hello
Got hello
```

### analysis: Meta (command 3)

Vulnerability: Stack Overflow via isoc99_scanf Self-made canary We are given an 32 bit ELF for Linux i386: Running it: Sweet, a stack address! We can provide input to the binary, lets test it for a stack overflow vulnerability: So it looks like we did trigger something else. Our next step is looking at the available functions in radare2: Looks like the binary consists of only main. NOTE: imp are imported functions from a library and between sym.libc_csu_init and sym.frame_dummy there is only one

```bash
python -c 'print "A"*512' | tee in | ./precision_a8f6f0590c177948fe06c76a1831e650
Buff: 0xffd7b798
Nope
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/pwn/precision-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/pwn/precision-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
