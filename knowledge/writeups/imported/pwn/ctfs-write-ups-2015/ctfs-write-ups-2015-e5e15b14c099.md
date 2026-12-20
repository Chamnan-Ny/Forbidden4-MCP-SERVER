# PoliCTF 2015: John's Shuffle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A7494F7BEE2F231`
> Repository: ctfs/write-ups-2015
> Original path: polictf-2015/pwnable/johns-shuffle/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/pwnable/johns-shuffle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Polictf 2015
**Difficulty:** 

## Description

by ezliang Running file on johns-shuffle: bash $ file johns-shuffle johns-shuffle: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=8a7ccb88d6259fdf5b193f17dc4d8183ada66b64, not stripped Checksec: bash gdb-peda$ checksec CANARY : disabled FORTIFY : disabled NX : ENABLED PIE : disabled RELRO : Partial Looks like a 32-bit binary with NX and partial RELRO; this gives an idea of how to approach the exploit. After tracing through my input, I found that it was being read in through an fgets call here: assembly .text:08048F57 mov dword ptr [esp+4], 44h ; n .text:08048F5F lea eax, [esp+2Ch] .text:08048F63 mov [esp],

## Concept

by ezliang Running file on johns-shuffle: bash $ file johns-shuffle johns-shuffle: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=8a7ccb88d6259fdf5b193f17dc4d8183ada66b64, not stripped Checksec: bash gdb-peda$ checksec CANARY : disabled FORTIFY : disabled NX : ENABLED PIE : disabled RELRO : Partial Looks like a 32-bit binary with NX and partial RELRO; this gives an idea of how to approach the exploit. After tracing through my input, I found that it was being read in through an fgets call here: assembly .text:08048F57 mov dword ptr [esp+4], 44h ; n .text:08048F5F lea eax, [esp+2Ch] .text:08048F63 mov [esp],

## Objective

Reproduce the documented solution for PoliCTF 2015: John's Shuffle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Another solution
- Yet another solution

## Tools

python, pwntools, gdb, checksec, file, john

## Phases

### exploitation: Another solution

by ctfhacker

Documented artifact:
>>> from pwn import *
>>> elf = ELF('johns-shuffle')
    Arch:          i386-32-little
    RELRO:         Partial RELRO
    Stack Canary:  No canary found
    NX:            NX enabled
    PIE:           No PIE

### exploitation: Yet another solution

by kokjo The first solution unshuffles the got.plt and the second is a probabilistic attack relying on 2 got.plt entries(read and system) being untouched. Both these exploits are trying to deal with the shuffling, but a much simpler solution can be achieved by remebering what a plt entry looks like: So the dynamic linker will lookup the symbol again if we call read@plt + 6 and thus bypass the got.plt entirely.

Documented artifact:
08048690 :
 8048690:       ff 25 0c b0 04 08       jmp    *0x804b00c            Jump to the address from the got.plt
 8048696:       68 00 00 00 00          push   $0x0                  First time? Call the dynamic linker
 804869b:       e9 e0 ff ff ff          jmp    8048680

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `polictf-2015/pwnable/johns-shuffle/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/pwnable/johns-shuffle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
