# goto (reverse-150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEADBAE08D4A3E1E`
> Repository: ByteBandits/writeups
> Original path: hackover-ctf-2015/reverse/goto/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hackover-ctf-2015/reverse/goto/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Hackover CTF 2015
**Difficulty:** 

## Description

Public hackover ctf 2015 write-up for goto (reverse-150).

## Concept

Reproduce the documented solution for goto (reverse-150) and recover the flag.

## Objective

Reproduce the documented solution for goto (reverse-150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/5 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gdb, file, binwalk

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file goto.bin
goto.bin: data
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
binwalk -e goto.bin

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
74            0x4A            gzip compressed data, maximum compression, has original file name: "rvs", from Unix, last modified: Thu Oct 15 19:19:35 2015

file _goto.bin.extracted/rvs
_goto.bin.extracted/rvs: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), for GNU/Linux 2.6.24, dynamically linked, interpreter \004, stripped
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./rvs
PASSWORD:

 <REDACTED_SECRET>
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
gdb-peda$ b *0x400630
Breakpoint 1 at 0x400630
gdb-peda$ b *0x4006aa
Breakpoint 2 at 0x4006aa
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
gdb-peda$ c
Continuing.
[----------------------------------registers-----------------------------------]
RAX: 0x60109e ("eSODoe#GtrWOEnr$Re1OONnt%Ao5ROIa ^Nr{DaE y&TCI\020sDgo#ET_\020l\020iu$DFU\020d\020v!%\020_S\020j\020e\020^\020{E\020k\020 \020&\020t_\020a\020y\020(\020hG\020s\020o\020^\020iO\020d\020u\020&\020sT\020j\020 \020*\020iO\020k\020u\020^\020s_\020l\020p\020&\020aW\020a\020,\020*\020dH\020s\020 \020@\020eE\020d\020n\020#\020cR\020j\020e\020\060\020oE\020k\020v\020$\020yE\020l\020e\020%\020}V\020"...)
RBX: 0x7fffffffdfe8 ('A' )
RCX: 0x4141414141414176 ('vAAAAAAA')
RDX: 0x602015 --> 0x0
RSI: 0x7ffff7ff4011 --> 0x0
RDI: 0x7fffffffdff9 --> 0x100000000000000
RBP: 0x602010 --> 0x6f6b636168 ('hacko')
RSP: 0x7fffffffdfe0 --> 0x7ffff7a431a8 --> 0xc001200002832
RIP: 0x4006aa (cmp    cl,0x10)
R8 : 0x7ffff7ff4011 --> 0x0
R9 : 0x0
R10: 0x10
R11: 0x246
R12: 0x40077f (xor    ebp,ebp)
R13: 0x7fffffffe120 --> 0x1
R14: 0x0
R15: 0x0
EFLAGS: 0x202 (carry parity adjust zero sign trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
   0x40069e:	mov    eax,0x601068
   0x4006a3:	add    rax,0x9
   0x4006a7:	mov    cl,BYTE PTR [rax-0x9]
=> 0x4006aa:	cmp    cl,0x10
   0x4006ad:	je     0x4006b6
   0x4006af:	mov    BYTE PTR [rdx],cl
   0x4006b1:	inc    rdx
   0x4006b4:	jmp    0x4006a3
[------------------------------------stack-------------------------------------]
0000| 0x7fffffffdfe0 --> 0x7ffff7a431a8 --> 0xc001200002832
0008| 0x7fffffffdfe8 ('A' )
0016| 0x7fffffffdff0 ("AAAAAAAA")
0024| 0x7fffffffdff8 --> 0x0
0032| 0x7fffffffe000 --> 0x1
0040| 0x7fffffffe008 --> 0x4008dd (add    rbx,0x1)
0048| 0x7fffffffe010 --> 0xf0b2dd
0056| 0x7fffffffe018 --> 0x0
[------------------------------------------------------------------------------]
Legend: code, data, rodata, value

Breakpoint 2, 0x00000000004006aa in ?? ()
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Continuing.
[----------------------------------registers-----------------------------------]
RAX: 0x6011d0 --> 0x1010107910691010 
RBX: 0x7fffffffdfe8 ('A' )
RCX: 0x4141414141414110 
RDX: 0x602037 --> 0x0 
RSI: 0x7ffff7ff4011 --> 0x0 
RDI: 0x7fffffffdff9 --> 0x100000000000000 
RBP: 0x602010 ("")
RSP: 0x7fffffffdfe0 --> 0x7ffff7a431a8 --> 0xc001200002832 
RIP: 0x4006aa (cmp    cl,0x10)
R8 : 0x7ffff7ff4011 --> 0x0 
R9 : 0x0 
R10: 0x10 
R11: 0x246 
R12: 0x40077f (xor    ebp,ebp)
R13: 0x7fffffffe120 --> 0x1 
R14: 0x0 
R15: 0x0
EFLAGS: 0x212 (carry parity ADJUST zero sign trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
   0x40069e:	mov    eax,0x601068
   0x4006a3:	add    rax,0x9
   0x4006a7:	mov    cl,BYTE PTR [rax-0x9]
=> 0x4006aa:	cmp    cl,0x10
   0x4006ad:	je     0x4006b6
   0x4006af:	mov    BYTE PTR [rdx],cl
   0x4006b1:	inc    rdx
   0x4006b4:	jmp    0x4006a3
[------------------------------------stack-------------------------------------]
0000| 0x7fffffffdfe0 --> 0x7ffff7a431a8 --> 0xc001200002832 
0008| 0x7fffffffdfe8 ('A' )
0016| 0x7fffff

## Source

- Repository: `ByteBandits/writeups`
- Path: `hackover-ctf-2015/reverse/goto/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/hackover-ctf-2015/reverse/goto/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
