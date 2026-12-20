# sudhackar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75CF89086D2CAE70`
> Repository: ByteBandits/writeups
> Original path: defcamp-quals-2015/reverse/r100/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/defcamp-quals-2015/reverse/r100/sudhackar/README.md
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

Extracted from a public write-up; not independently executed. Static parse check: 2/5 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gdb, objdump, file, strace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file r100.bin
r100.bin: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.24, BuildID[sha1]=0f464824cc8ee321ef9a80a799c70b1b6aec8168, stripped
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./r100.bin
Enter the password: 
 <REDACTED_SECRET>
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
strace ./r100.bin
.
.
ptrace(PTRACE_TRACEME, 0, 0, 0)         = -1 EPERM (Operation not permitted)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
objdump -d sep_15/d-ctf/r100.bin | grep \
0000000000400600 :
  4007da:	e8 21 fe ff ff       	callq  400600
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
gdb-peda$ b *0x4007df
Breakpoint 1 at 0x4007df
gdb-peda$ r
.
.
gdb-peda$ set $rax=0
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
int check(char *input)
{
  int i;
  char p1[8] = "Dufhbmf"; // [bp-20h]
  char p2[8] = "pG`imos"; // [bp-18h]
  char p3[8] = "ewUglpt"; // [bp-10h]
  for ( i = 0; i <= 11; ++i )
  {
    if ( p1[8 * (i % 3)] + 2 * (i / 3)) - (input[i]) != 1 )
      return 1;
  }
  return 0;
}
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `defcamp-quals-2015/reverse/r100/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/defcamp-quals-2015/reverse/r100/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
