# char

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C5065AAA8BC096B`
> Repository: pwning/public-writeup
> Original path: 0ctf2017/char/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/char/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 CTF 2017
**Difficulty:** 

## Description

We are given a 32-bit binary that maps the provided libc.so at 0x5555e000, then calls a function with a trivial buffer overflow. The one catch is that the input is first validated - the program exits immediately if the input contains any bytes outside of [0x20, 0x7f). As a result, we have straightforward ROP, but are limited to gadgets with valid addresses. Using a quick function to search for valid gadgets, we found pop edi; ret, pop esi; ret, pop ebp; ret, and int 0x80 gadgets. This isn't enough to setup the arguments to a syscall, so we noticed that pusha; ret and popa; ret gadgets were present, and could be used to move values between registers by doing a popa misaligned with a pusha. The next challenge is that the string "/bin/sh" does not get mapped to a good address. To get this, we try to build this address by adding valid values together. we used the following gadgets: The mask_

## Concept

We are given a 32-bit binary that maps the provided libc.so at 0x5555e000, then calls a function with a trivial buffer overflow. The one catch is that the input is first validated - the program exits immediately if the input contains any bytes outside of [0x20, 0x7f). As a result, we have straightforward ROP, but are limited to gadgets with valid addresses. Using a quick function to search for valid gadgets, we found pop edi; ret, pop esi; ret, pop ebp; ret, and int 0x80 gadgets. This isn't enough to setup the arguments to a syscall, so we noticed that pusha; ret and popa; ret gadgets were present, and could be used to move values between registers by doing a popa misaligned with a pusha. The next challenge is that the string "/bin/sh" does not get mapped to a good address. To get this, we try to build this address by adding valid values together. we used the following gadgets: The mask_

## Objective

Reproduce the documented solution for char and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- char - Pwnable Challenge
- char - Pwnable Challenge (command 2)

## Phases

### analysis: char - Pwnable Challenge

We are given a 32-bit binary that maps the provided libc.so at 0x5555e000, then calls a function with a trivial buffer overflow. The one catch is that the input is first validated - the program exits immediately if the input contains any bytes outside of [0x20, 0x7f). As a result, we have straightforward ROP, but are limited to gadgets with valid addresses. Using a quick function to search for valid gadgets, we found pop edi; ret, pop esi; ret, pop ebp; ret, and int 0x80 gadgets. This isn't enou

Documented artifact:
mask_and_ror:
  mov eax, [esp+4]
  and eax, 0xffff
  ror ax, 0x8
  ret

add_edx_eax:
  add eax, edx
  ret

### analysis: char - Pwnable Challenge (command 2)

We are given a 32-bit binary that maps the provided libc.so at 0x5555e000, then calls a function with a trivial buffer overflow. The one catch is that the input is first validated - the program exits immediately if the input contains any bytes outside of [0x20, 0x7f). As a result, we have straightforward ROP, but are limited to gadgets with valid addresses. Using a quick function to search for valid gadgets, we found pop edi; ret, pop esi; ret, pop ebp; ret, and int 0x80 gadgets. This isn't enou

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `0ctf2017/char/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/char/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
