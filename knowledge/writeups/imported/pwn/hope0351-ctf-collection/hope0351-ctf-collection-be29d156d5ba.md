# Bit flipping: Pwning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-096D572F265C4485`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/Challenges/bit_flip.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Challenges/bit_flip.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Collection
**Difficulty:** 

## Description

This is the function which will flip the address by n bits. It takes 2 input via scanf, one being a hex formatted address and second being the amount of times we want to flip that address. v1: This will be the address. v2 : This will be the number of times we want to flip that address. Pwning time Now, 5 times is not enough to do something cleverish and useful, so first we need to overwrite any GOT which is being called after the function exits, the only funtion which is called after do_flip done executing is exit and printf. Firstly, let's get the GOT address of all the functions:- Address of _start and main:- Let's see the bit representation of exit.got, main and _start:- The one which is

## Concept

This is the function which will flip the address by n bits. It takes 2 input via scanf, one being a hex formatted address and second being the amount of times we want to flip that address. v1: This will be the address. v2 : This will be the number of times we want to flip that address. Pwning time Now, 5 times is not enough to do something cleverish and useful, so first we need to overwrite any GOT which is being called after the function exits, the only funtion which is called after do_flip done executing is exit and printf. Firstly, let's get the GOT address of all the functions:- Address of _start and main:- Let's see the bit representation of exit.got, main and _start:- The one which is

## Objective

Reproduce the documented solution for Bit flipping: Pwning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Disassembly of `do_flip
- Disassembly of `do_flip` (command 2)
- Disassembly of `do_flip` (command 3)

## Tools

pwntools, gdb

## Phases

### analysis: Disassembly of `do_flip`

This is the function which will flip the address by n bits. It takes 2 input via scanf, one being a hex formatted address and second being the amount of times we want to flip that address. v1: This will be the address. v2 : This will be the number of times we want to flip that address. Pwning time Now, 5 times is not enough to do something cleverish and useful, so first we need to overwrite any GOT which is being called after the function exits, the only funtion which is called after do_flip don

```c
unsigned __int64 do_flip()
{
  unsigned int v1; // [rsp+Ch] [rbp-14h]
  _BYTE *v2; // [rsp+10h] [rbp-10h]
  unsigned __int64 v3; // [rsp+18h] [rbp-8h]

  v3 = __readfsqword(0x28u);
  printf("Enter addr:bit to flip: ");
  __isoc99_fscanf(stdin, "%p:%u", &v2, &v1);
  if ( v1 > 7 )
    exit(1);
  *v2 ^= 1 << v1;
  return __readfsqword(0x28u);
}
```

**Expected:** [0x601018] localtime@GLIBC_2.2.5  →  0x4006c6
[0x601020] __isoc99_fscanf@GLIBC_2.7  →  0x4006d6
[0x601028] puts@GLIBC_2.2.5  →  0x4006e6
[0x601030] __stack_chk_fail@GLIBC_2.4  →  0x4006f6
[0x601038] asctime@GLIBC_2.2.5  →  0x400706
[0x601040] printf@GLIBC_2.2.5  →  0x400716
[0x601048] snprintf@GLIBC_2.2.5  →  0x400726
[0x601050] alarm@GLIBC_2.2.5  →  0x400736
[0x601058] time@GLIBC_2.2.5  →  0x400746
[0x601060] setvbuf@GLIBC_2.2.5  →  0x400756
[0x601068] exit@GLIBC_2.2.5  →  0x400766

### analysis: Disassembly of `do_flip` (command 2)

This is the function which will flip the address by n bits. It takes 2 input via scanf, one being a hex formatted address and second being the amount of times we want to flip that address. v1: This will be the address. v2 : This will be the number of times we want to flip that address. Pwning time Now, 5 times is not enough to do something cleverish and useful, so first we need to overwrite any GOT which is being called after the function exits, the only funtion which is called after do_flip don

Documented artifact:
gef➤  p _start
$3 = {} 0x400770 
gef➤  p main
$4 = {} 0x400940

**Expected:** [0x601018] localtime@GLIBC_2.2.5  →  0x4006c6
[0x601020] __isoc99_fscanf@GLIBC_2.7  →  0x4006d6
[0x601028] puts@GLIBC_2.2.5  →  0x4006e6
[0x601030] __stack_chk_fail@GLIBC_2.4  →  0x4006f6
[0x601038] asctime@GLIBC_2.2.5  →  0x400706
[0x601040] printf@GLIBC_2.2.5  →  0x400716
[0x601048] snprintf@GLIBC_2.2.5  →  0x400726
[0x601050] alarm@GLIBC_2.2.5  →  0x400736
[0x601058] time@GLIBC_2.2.5  →  0x400746
[0x601060] setvbuf@GLIBC_2.2.5  →  0x400756
[0x601068] exit@GLIBC_2.2.5  →  0x400766

### analysis: Disassembly of `do_flip` (command 3)

This is the function which will flip the address by n bits. It takes 2 input via scanf, one being a hex formatted address and second being the amount of times we want to flip that address. v1: This will be the address. v2 : This will be the number of times we want to flip that address. Pwning time Now, 5 times is not enough to do something cleverish and useful, so first we need to overwrite any GOT which is being called after the function exits, the only funtion which is called after do_flip don

```py
>>> main = 0x400940
>>> start = 0x400770
>>> exit = 0x400766
>>> bin(main)[2:]
'10000000000100101000000'
>>> bin(start)[2:]
'10000000000011101110000'
>>> bin(exit)[2:]
'10000000000011101100110'
```

**Expected:** [0x601018] localtime@GLIBC_2.2.5  →  0x4006c6
[0x601020] __isoc99_fscanf@GLIBC_2.7  →  0x4006d6
[0x601028] puts@GLIBC_2.2.5  →  0x4006e6
[0x601030] __stack_chk_fail@GLIBC_2.4  →  0x4006f6
[0x601038] asctime@GLIBC_2.2.5  →  0x400706
[0x601040] printf@GLIBC_2.2.5  →  0x400716
[0x601048] snprintf@GLIBC_2.2.5  →  0x400726
[0x601050] alarm@GLIBC_2.2.5  →  0x400736
[0x601058] time@GLIBC_2.2.5  →  0x400746
[0x601060] setvbuf@GLIBC_2.2.5  →  0x400756
[0x601068] exit@GLIBC_2.2.5  →  0x400766

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/Challenges/bit_flip.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Challenges/bit_flip.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
