# il

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8AF3C4C38C604C8`
> Repository: pwning/public-writeup
> Original path: twctf2020/il/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/il/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

We're given a Linux binary called il, which is a .NET Core stub program that loads a .NET assembly called il.dll. We can use dnSpy to decompile il.dll. It's very simple: all it does is read up to 2053 bytes of data from stdin (base64-encoded), then write those bytes into a specific offset of another .NET assembly called ilstub.dll. It then loads the modified binary using Assembly.load, grabs the function IlStub.Stub.Func, and calls it with the argument 0x1337. ilstub.dll is also a simple .NET assembly containined the aforementioned function. We can see that the user's input bytes are written directly into the IL bytecode of IlStub.Stub.Func. Therefore, we're basically being asked to write so

## Concept

We're given a Linux binary called il, which is a .NET Core stub program that loads a .NET assembly called il.dll. We can use dnSpy to decompile il.dll. It's very simple: all it does is read up to 2053 bytes of data from stdin (base64-encoded), then write those bytes into a specific offset of another .NET assembly called ilstub.dll. It then loads the modified binary using Assembly.load, grabs the function IlStub.Stub.Func, and calls it with the argument 0x1337. ilstub.dll is also a simple .NET assembly containined the aforementioned function. We can see that the user's input bytes are written directly into the IL bytecode of IlStub.Stub.Func. Therefore, we're basically being asked to write so

## Objective

Reproduce the documented solution for il and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

gdb

## Phases

### exploitation: Solution

We discovered that we can use unsafe opcodes, as long as they otherwise pass the bytecode verifier (don't use too much stack, don't operate on the wrong types, don't unbalance the stack, etc.). Unsafe opcodes, as the name implies, are opcodes which allow you to read or write through addresses (rather than through references, as safe code would), and therefore completely break the memory safety of the .NET runtime. It also turns out that the code is fully JITted, which means that there's a lot of

Documented artifact:
0f 00
; add 8 twice
1e 6e 58
1e 6e 58
; deref stack slot
4c
; write shellcode (dup, ldc.i4, stind.i, then add 4)
25 20 488d 3df9 df 1a 6e 58
25 20 ffff ff48 df 1a 6e 58
25 20 83c7 1531 df 1a 6e 58
25 20 f631 d231 df 1a 6e 58
25 20 c0b0 3b0f df 1a 6e 58
25 20 052f 6269 df 1a 6e 58
25 20 6e2f 7368 df 1a 6e 58
25 20 0000 0000 df 1a 6e 58
; ret - shellcode executed
2a

**Expected:** return address - and the saved return address points to another rwx page! So our plan is very simple: use ldarga to get the stack address, offset it to point to the return address, load the return address, and write shellcode there.

### exploitation: Solution (command 2)

We discovered that we can use unsafe opcodes, as long as they otherwise pass the bytecode verifier (don't use too much stack, don't operate on the wrong types, don't unbalance the stack, etc.). Unsafe opcodes, as the name implies, are opcodes which allow you to read or write through addresses (rather than through references, as safe code would), and therefore completely break the memory safety of the .NET runtime. It also turns out that the code is fully JITted, which means that there's a lot of

Documented artifact:
/* 0x0000025C 0F00         */ IL_0000: ldarga.s  arg
	/* 0x0000025E 1E           */ IL_0002: ldc.i4.8
	/* 0x0000025F 6E           */ IL_0003: conv.u8
	/* 0x00000260 58           */ IL_0004: add
	/* 0x00000261 1E           */ IL_0005: ldc.i4.8
	/* 0x00000262 6E           */ IL_0006: conv.u8
	/* 0x00000263 58           */ IL_0007: add
	/* 0x00000264 4C           */ IL_0008: ldind.i8
	/* 0x00000265 25           */ IL_0009: dup
	/* 0x00000266 20488D3DF9   */ IL_000A: ldc.i4    -113406648
	/* 0x0000026B DF           */ IL_000F: stind.i
	/* 0x0000026C 1A           */ IL_0010: ldc.i4.4
	/* 0x0000026D 6E           */ IL_0011: conv.u8
	/* 0x0000026E 58           */ IL_0012: add
	/* 0x0000026F 25           */ IL_0013: dup
	/* 0x00000270 20FFFFFF48   */ IL_0014: ldc.i4    1224736767
	/* 0x00000275 DF           */ IL_0019: stind.i
	/* 0x00000276 1A           */ IL_001A: ldc.i4.4
	/* 0x00000277 6E           */ IL_001B: conv.u8
	/* 0x00000278 58           */ IL_001C: add
	/* 0

**Expected:** return address - and the saved return address points to another rwx page! So our plan is very simple: use ldarga to get the stack address, offset it to point to the return address, load the return address, and write shellcode there.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/il/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/il/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
