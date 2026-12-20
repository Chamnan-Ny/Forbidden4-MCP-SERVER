# polyshell

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B7DE7DE39087738`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/midnightsun-ctf-2019-quals/polyshell/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/polyshell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for polyshell.

## Concept

Reproduce the documented solution for polyshell and recover the flag.

## Objective

Reproduce the documented solution for polyshell and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

netcat, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nc polyshell-01.play.midnightsunctf.se 30000

Welcome to the polyglot challenge!
Your task is to create a shellcode that can run on the following architectures:
x86
x86-64
ARM
ARM64
MIPS-LE

The shellcode must run within 1 second(s) and may run for at most 100000 cycles.
The code must perform a syscall on each platform according to the following paramters:
Syscall number: 234
Argument 1: 52790
Argument 2: A pointer to the string "sharp"

You submit your code as a hex encoded string of max 4096 characters (2048 bytes)

Your shellcode: ^C
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
eb 1e 00 32    # 0x00  x86,x86_64 jump to 0x6b. everything else nop
04 00 42 10    # 0x04  MIPS jump to 0x18. both ARMs nop
eb 69 00 32    # 0x08  nop for MIPs due to branch delayed slots T_T
00 00 00 ea    # 0x0c  ARM jump to 0x14. ARM64 nop
3c 00 00 14    # 0x10  ARM64 jump to final payload (0x100)
7a 00 00 ea    # 0x14  ARM jump to final payload (0x200)
b9 00 00 10    # 0x18  MIPS jump to final payload (0x300)
00 00 00 00    # 0x1c  MIPS branch delayed slot nop shit
31 c0 40 90    # 0x20  x86,x86_64 differentiator
74 05          # 0x24  x64 jump to 0x2b
e9 d5 03 00 00 # 0x26  x86 jump to final payload (0x400)
e9 d0 04 00 00 # 0x2b  x64 jump to final payload (0x500)

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/midnightsun-ctf-2019-quals/polyshell/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/midnightsun-ctf-2019-quals/polyshell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
