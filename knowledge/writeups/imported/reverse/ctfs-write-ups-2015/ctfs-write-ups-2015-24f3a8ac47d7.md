# ASIS Quals CTF 2015: Leach

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3DF50F8874346AD`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/reverse/leach/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/reverse/leach/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

This writeup is based on following writeups: (IDA pseudocode, tables) (LD_PRELOAD trick) Indonesian (LD_PRELOAD trick) by polym Keywords: x86-64 Executable for Linux LD_PRELOAD We are given a xz-compressed x86-64 Executable for Linux that we extract using unxz: Running it: We open the binary in radare2 and have a look at the main function (in summary visual graph mode): We can see the following: A call to pthread_create in the first basic block (bb) 0x40107d A big loop from bb 0x4011e7 to bb 0x4011eb, with bb 0x4011eb containing the conditional clause to the loop. Two time and one sleep calls as well as several string manipulation function calls and a call to the function fcn.00400d65 in bb

## Concept

This writeup is based on following writeups: (IDA pseudocode, tables) (LD_PRELOAD trick) Indonesian (LD_PRELOAD trick) by polym Keywords: x86-64 Executable for Linux LD_PRELOAD We are given a xz-compressed x86-64 Executable for Linux that we extract using unxz: Running it: We open the binary in radare2 and have a look at the main function (in summary visual graph mode): We can see the following: A call to pthread_create in the first basic block (bb) 0x40107d A big loop from bb 0x4011e7 to bb 0x4011eb, with bb 0x4011eb containing the conditional clause to the loop. Two time and one sleep calls as well as several string manipulation function calls and a call to the function fcn.00400d65 in bb

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Leach and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, radare2, ltrace

## Phases

### analysis: Write-up

This writeup is based on following writeups: (IDA pseudocode, tables) (LD_PRELOAD trick) Indonesian (LD_PRELOAD trick) by polym Keywords: x86-64 Executable for Linux LD_PRELOAD We are given a xz-compressed x86-64 Executable for Linux that we extract using unxz: Running it: We open the binary in radare2 and have a look at the main function (in summary visual graph mode): We can see the following: A call to pthread_create in the first basic block (bb) 0x40107d A big loop from bb 0x4011e7 to bb 0x4

```bash
file leach_bc83626319ab77ade5408f6ea222920e
leach_bc83626319ab77ade5408f6ea222920e: XZ compressed data
unxz  leach
file leach
leach: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=8088f52df79142c83d3c30224edf2535066a9768, stripped
```

### analysis: Write-up (command 2)

This writeup is based on following writeups: (IDA pseudocode, tables) (LD_PRELOAD trick) Indonesian (LD_PRELOAD trick) by polym Keywords: x86-64 Executable for Linux LD_PRELOAD We are given a xz-compressed x86-64 Executable for Linux that we extract using unxz: Running it: We open the binary in radare2 and have a look at the main function (in summary visual graph mode): We can see the following: A call to pthread_create in the first basic block (bb) 0x40107d A big loop from bb 0x4011e7 to bb 0x4

```bash
./leach
this may take too long time ... :)

##############################
#|                          |#
#                            #
#                            #
#                            #
#                            #
#                            #
#       o                    #
#                            #
##############################
```

### analysis: Write-up (command 3)

This writeup is based on following writeups: (IDA pseudocode, tables) (LD_PRELOAD trick) Indonesian (LD_PRELOAD trick) by polym Keywords: x86-64 Executable for Linux LD_PRELOAD We are given a xz-compressed x86-64 Executable for Linux that we extract using unxz: Running it: We open the binary in radare2 and have a look at the main function (in summary visual graph mode): We can see the following: A call to pthread_create in the first basic block (bb) 0x40107d A big loop from bb 0x4011e7 to bb 0x4

```bash
ltrace ./leach             #
__libc_start_main(0x40107d, 1, 0x7fff34141078, 0x401220 
puts("this may take too long time ... "...this may take too long time ... :)
)           = 35
pthread_create(0x7fff34140e98, 0, 0x400ee9, 0)        = 0
setbuf(0x7f43dfe55400, 0)                             = 
time(0)                                               = 1471765605
sleep(4300
##############################
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/reverse/leach/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/reverse/leach/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
