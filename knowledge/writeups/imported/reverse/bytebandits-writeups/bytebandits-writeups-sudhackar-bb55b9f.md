# sudhackar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5B8AC19C3D59508`
> Repository: ByteBandits/writeups
> Original path: defcamp-quals-2015/reverse/r200/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/defcamp-quals-2015/reverse/r200/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Defcamp Quals 2015
**Difficulty:** 

## Description

Public defcamp quals 2015 write-up for sudhackar.

## Concept

Reproduce the documented solution for sudhackar and recover the flag.

## Objective

Reproduce the documented solution for sudhackar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gdb, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file r200.bin
r200.bin: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.24, BuildID[sha1]=22e68980e521b43c90688ed0693df78150b10211, stripped
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
gdb-peda$ b *0x40087d
Breakpoint 1 at 0x40087d
gdb-peda$ r
.
.
gdb-peda$ set $rax=0
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```asm
mov    DWORD PTR [rbp-0x20],0x5
   mov    DWORD PTR [rbp-0x1c],0x2
   mov    DWORD PTR [rbp-0x18],0x7
   mov    DWORD PTR [rbp-0x14],0x2
   mov    DWORD PTR [rbp-0x10],0x5
   mov    DWORD PTR [rbp-0xc],0x6
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
0x4007af:	mov    rax,QWORD PTR [rip+0x2008ca]        # 0x601080
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
gdb-peda$ x/2xw 0x602010
0x602010:	0x00000001	0x0000006e
gdb-peda$ x/2xw 0x602030
0x602030:	0x00000002	0x0000006f
gdb-peda$ x/2xw 0x602050
0x602050:	0x00000003	0x00000070
gdb-peda$ x/2xw 0x602070
0x602070:	0x00000004	0x00000071
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `defcamp-quals-2015/reverse/r200/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/defcamp-quals-2015/reverse/r200/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
