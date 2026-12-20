# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EB05FA2E4EBAD14`
> Repository: ctfs/write-ups-2015
> Original path: nullcon-hackim-2015/exploit-2/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nullcon-hackim-2015/exploit-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Nullcon Hackim 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: or

## Concept

by polym This writeup is based on following writeups: or

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

socat, python, pwntools, gdb, file, radare2, strace

## Phases

### analysis: Meta

Keywords: seccomp sandboxing Provide shellcode to program We are given a non-stripped i386 32bit ELF for Linux: Running it the first time: I'm running the binary on an Ubuntu 14.04: To install the needed library (for i386 architecture) for this challenge, we do the following: After providing a flag file, it seems we can provide input the binary - but nothing happens! First, read what seccomp actually is, e.g. here to find out that it seems to be a sandbox to only allow certain system calls: exit

```bash
file sbox
sbox: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=4a1f7a461b8539b7e230cafbf628cf55d465c61e, not stripped
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 4000: Done
[+] Recieving all data: Done (256B)
[*] Closed connection to localhost port 4000
d3sp3r4t3_sh3llc0d3
\x00\x00\x00\x00\x00[...]

### analysis: Meta (command 2)

Keywords: seccomp sandboxing Provide shellcode to program We are given a non-stripped i386 32bit ELF for Linux: Running it the first time: I'm running the binary on an Ubuntu 14.04: To install the needed library (for i386 architecture) for this challenge, we do the following: After providing a flag file, it seems we can provide input the binary - but nothing happens! First, read what seccomp actually is, e.g. here to find out that it seems to be a sandbox to only allow certain system calls: exit

```bash
./sbox
./sbox: error while loading shared libraries: libseccomp.so.2: cannot open shared object file: No such file or directory
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 4000: Done
[+] Recieving all data: Done (256B)
[*] Closed connection to localhost port 4000
d3sp3r4t3_sh3llc0d3
\x00\x00\x00\x00\x00[...]

### analysis: Meta (command 3)

Keywords: seccomp sandboxing Provide shellcode to program We are given a non-stripped i386 32bit ELF for Linux: Running it the first time: I'm running the binary on an Ubuntu 14.04: To install the needed library (for i386 architecture) for this challenge, we do the following: After providing a flag file, it seems we can provide input the binary - but nothing happens! First, read what seccomp actually is, e.g. here to find out that it seems to be a sandbox to only allow certain system calls: exit

```bash
lsb_release -r
Release: 14.04
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 4000: Done
[+] Recieving all data: Done (256B)
[*] Closed connection to localhost port 4000
d3sp3r4t3_sh3llc0d3
\x00\x00\x00\x00\x00[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `nullcon-hackim-2015/exploit-2/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/nullcon-hackim-2015/exploit-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
