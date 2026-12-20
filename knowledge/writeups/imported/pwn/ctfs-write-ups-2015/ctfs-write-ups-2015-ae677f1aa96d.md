# 32C3 CTF 2015 : readme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4425BC86FF00FF90`
> Repository: ctfs/write-ups-2015
> Original path: 32c3-ctf-2015/pwn/readme-200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/32c3-ctf-2015/pwn/readme-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 32 C 3 CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: (Common understanding) (IDA decompiled source) (Detailed understanding) Chinese (Detailed understanding) Japanese (Detailed description, however in Japanese :()

## Concept

by polym This writeup is based on following writeups: (Common understanding) (IDA decompiled source) (Detailed understanding) Chinese (Detailed understanding) Japanese (Detailed description, however in Japanese :()

## Objective

Reproduce the documented solution for 32C3 CTF 2015 : readme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, socat, python, gdb, checksec, file, radare2, ltrace

## Phases

### analysis: Meta

Keywords: Stack Buffer Overflow sbo at _IO_gets Stack Smashing Protection Infoleak sspi Similar challenges: ekoparty-pre-ctf-2015/pwn/smashing-the-stack-for-fun-and-profit We are given a gzipped tar archive that contains an x86-64bit stripped ELF for Linux: Running it: We can provide a name and a flag that overwrites the old flag. Running ltrace -s 256 -f ./readme.bin 2> /tmp/out and checking the output of /tmp/out: We notice that our first input is read using _IO_gets, causing the stack buffer

```bash
file readme.bin
readme.bin: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=7d3dcaa17ebe1662eec1900f735765bd990742f9, stripped
```

**Expected:** $ $ lt ./readme.bin 
Hello!
What's your name? myname
Nice to meet you, myname.
Please overwrite the flag: myflag
Thank you, bye!
$ tail -f /tmp/out 
[pid 2732] __libc_start_main(0x4006d0, 1, 0x7fff52713028, 0x4008b0 
[pid 2732] setbuf(0x7f430f9d2400, 0)                  = 
[pid 2732] __printf_chk(1, 0x400934, 0x7f430f9d39e0, 0xfbad2084) = 25
[pid 2732] _IO_gets(0x7fff52712e10, 0x7f430f9d39e0, 25, -1) = 0x7fff52712e10
[pid 2732] __printf_chk(1, 0x400960, 0x7fff52712e10, 0xfbad2288) = 53
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'm'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'y'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'f'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'l'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'a'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'g'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = '\n'
[pid 2732] memset(0x600d26, '\0', 26)                 = 0x600d26
[
...
[0x004006ee]> izz | grep 32C3
vaddr=0x00600d20 paddr=0x00000d20 ordinal=029 sz=32 len=31 section=.data type=ascii string=32C3_TheServerHasTheFlagHere...
...
# Terminal 1: Run the service
$ exec s

### analysis: Meta (command 2)

Keywords: Stack Buffer Overflow sbo at _IO_gets Stack Smashing Protection Infoleak sspi Similar challenges: ekoparty-pre-ctf-2015/pwn/smashing-the-stack-for-fun-and-profit We are given a gzipped tar archive that contains an x86-64bit stripped ELF for Linux: Running it: We can provide a name and a flag that overwrites the old flag. Running ltrace -s 256 -f ./readme.bin 2> /tmp/out and checking the output of /tmp/out: We notice that our first input is read using _IO_gets, causing the stack buffer

```bash
./readme.bin
Hello!
What's your name? name
Nice to meet you, name.
Please overwrite the flag: flag
Thank you, bye!
```

**Expected:** $ $ lt ./readme.bin 
Hello!
What's your name? myname
Nice to meet you, myname.
Please overwrite the flag: myflag
Thank you, bye!
$ tail -f /tmp/out 
[pid 2732] __libc_start_main(0x4006d0, 1, 0x7fff52713028, 0x4008b0 
[pid 2732] setbuf(0x7f430f9d2400, 0)                  = 
[pid 2732] __printf_chk(1, 0x400934, 0x7f430f9d39e0, 0xfbad2084) = 25
[pid 2732] _IO_gets(0x7fff52712e10, 0x7f430f9d39e0, 25, -1) = 0x7fff52712e10
[pid 2732] __printf_chk(1, 0x400960, 0x7fff52712e10, 0xfbad2288) = 53
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'm'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'y'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'f'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'l'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'a'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'g'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = '\n'
[pid 2732] memset(0x600d26, '\0', 26)                 = 0x600d26
[
...
[0x004006ee]> izz | grep 32C3
vaddr=0x00600d20 paddr=0x00000d20 ordinal=029 sz=32 len=31 section=.data type=ascii string=32C3_TheServerHasTheFlagHere...
...
# Terminal 1: Run the service
$ exec s

### analysis: Meta (command 3)

Keywords: Stack Buffer Overflow sbo at _IO_gets Stack Smashing Protection Infoleak sspi Similar challenges: ekoparty-pre-ctf-2015/pwn/smashing-the-stack-for-fun-and-profit We are given a gzipped tar archive that contains an x86-64bit stripped ELF for Linux: Running it: We can provide a name and a flag that overwrites the old flag. Running ltrace -s 256 -f ./readme.bin 2> /tmp/out and checking the output of /tmp/out: We notice that our first input is read using _IO_gets, causing the stack buffer

```bash
p -c 'print "A"*0x200+"\n"+"A"*0x200+"\n"' | ./readme.bin
Hello!
What's your name? Nice to meet you, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA.
Please overwrite the flag: Thank you, bye!
*** stack smashing detected ***: ./readme.bin terminated
Aborted (core dumped)
```

**Expected:** $ $ lt ./readme.bin 
Hello!
What's your name? myname
Nice to meet you, myname.
Please overwrite the flag: myflag
Thank you, bye!
$ tail -f /tmp/out 
[pid 2732] __libc_start_main(0x4006d0, 1, 0x7fff52713028, 0x4008b0 
[pid 2732] setbuf(0x7f430f9d2400, 0)                  = 
[pid 2732] __printf_chk(1, 0x400934, 0x7f430f9d39e0, 0xfbad2084) = 25
[pid 2732] _IO_gets(0x7fff52712e10, 0x7f430f9d39e0, 25, -1) = 0x7fff52712e10
[pid 2732] __printf_chk(1, 0x400960, 0x7fff52712e10, 0xfbad2288) = 53
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'm'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'y'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'f'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'l'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'a'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = 'g'
[pid 2732] _IO_getc(0x7f430f9d2640)                   = '\n'
[pid 2732] memset(0x600d26, '\0', 26)                 = 0x600d26
[
...
[0x004006ee]> izz | grep 32C3
vaddr=0x00600d20 paddr=0x00000d20 ordinal=029 sz=32 len=31 section=.data type=ascii string=32C3_TheServerHasTheFlagHere...
...
# Terminal 1: Run the service
$ exec s

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `32c3-ctf-2015/pwn/readme-200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/32c3-ctf-2015/pwn/readme-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
