# control (re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E938AE50A21E04C`
> Repository: ByteBandits/writeups
> Original path: csaw-finals-2021/reverse/control/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-finals-2021/reverse/control/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CSAW Finals 2021
**Difficulty:** 

## Description

Public csaw finals 2021 write-up for control (re).

## Concept

Reproduce the documented solution for control (re) and recover the flag.

## Objective

Reproduce the documented solution for control (re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [csaw] file control control.bin
control:     ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=4276a8d2c0e4c4a4e0e444f7f10d3f4b2c2b0409, for GNU/Linux 3.2.0, stripped
control.bin: data

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
while ( op >= 0 )
  {
    op = ptr[vip];
    if ( (op & 0x40000) != 0 )
      c = r6 + r7;
    if ( (op & 0x80000) != 0 )
      c = r6 * r7;
    if ( (op & 0x20000) != 0 )
    {
      if ( r7 > r7;
      c = v3;
    }
    if ( (op & 0x100000) != 0 )
      c = r6 ^ r7;
    if ( (op & 0x200000) != 0 )
      c = r6 == r7;
    if ( (op & 4) != 0 )
      ridx = r1;
    if ( (op & 0x20) != 0 )
      ridx = r2;
    if ( (op & 0x100) != 0 )
      ridx = r3;
    if ( (op & 0x800) != 0 )
      ridx = r4;
    if ( (op & 0x4000) != 0 )
      ridx = r5;
    if ( (op & 2) != 0 )
      c = r1;
    if ( (op & 0x10) != 0 )
      c = r2;
    if ( (op & 0x80) != 0 )
      c = r3;
    if ( (op & 0x400) != 0 )
      c = r4;
    if ( (op & 0x2000) != 0 )
      c = r5;
    if ( (op & 0x800000) != 0 )
      c = dword_4080[ridx];
    if ( (op & 0x4000000) != 0 )
      c = ptr[vip + 1];
    if ( (op & 0x8000000) != 0 )
      c = ptr[ridx];
    if ( (op & 0x2000000) != 0 )
      c = getchar();
    if ( (op & 1) != 0 )
      r1 = c;
    if ( (op & 8) != 0 )
      r2 = c;
    if ( (op & 0x40) != 0 )
      r3 = c;
    if ( (op & 0x200) != 0 )
      r4 = c;
    if ( (op & 0x1000) != 0 )
      r5 = c;
    if ( (op & 0x8000) != 0 )
      r6 = c;
    if ( (op & 0x10000) != 0 )
      r7 = c;
    if ( (op & 0x400000) != 0 )
      dword_4080[ridx] = c;
    if ( (op & 0x1000000) != 0 )
      putchar(c);
    if ( (op & 0x10000000) != 0 )
      ++vip;
    if ( (op & 0x20000000) != 0 )
      vip += 2;
    if ( (op & 0x40000000) != 0 )
      vip = c;
  }
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
0x0 : c = ffff
r5 = c
vip += 2
0x2 : c = 47e
vip = c
...
0x47e : c = 594
r1 = c
vip += 2
0x480 : ridx = r5
c = 488
dword_4080[ridx] = c
vip += 2
0x482 : c = r5
r6 = c
++vip
0x483 : c = ffffffff
r7 = c
vip += 2
0x485 : c = r6 + r7
r5 = c
++vip
0x486 : c = 51
vip = c
0x487 : c = r2
r1 = c
r3 = c
0x488 : c = 9ad
r1 = c
vip += 2

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
0x0 : r5 = ffff
0x2 : vip = 47e
...
0x47e : r1 = 594
0x480 : ridx = r5
dword_4080[ridx] = 488
0x482 : r6 = r5
0x483 : r7 = ffffffff
0x485 : r5 = r6 + r7
0x486 : vip = 51
0x487 : r1 = r2
r3 = c
0x488 : r1 = 9ad

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
0x51 : ridx = r5 ; print text to stdout
0x19b : r6 = r1 ; length check 
0x1b6 : r7 = 7d ; close bracket check
0x1f6 : r3 = 41c64e6d ; rand
0x218 : ridx = r5 ; fuck 3 bit split
0x232 : dword_4080[ridx] = r4 ; save lsb and right shift loop for r1
0x24b : r3 = 0 ; fuck 2
0x257 : r4 = dword_4080[ridx] ; input bytes after <REDACTED_FLAG>
0x26e : vip = 218 ; go to split to bits
0x30a : ridx = r5 ; change bits
0x314 : r3 = dword_4080[ridx] ; bit xchange
0x3ce : ridx = r5 ; fuck 1
0x421 : r6 = r1 ; fuck this check only
0x530 : r6 = r1 ; initial check succcess??
0x544 : r1 = d42 ; print Checking flag...
0x55d : r6 = r6 == r7 ; last check but what?

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```cpp
VOID logme(ADDRINT ip, CONTEXT *ctx)
{
  if ((ip & 0xff) != 0x6a)
  {
    return;
  }
  PIN_REGISTER regval;
  PIN_GetContextRegval(ctx, REG_EDX, reinterpret_cast(&regval));
  outFile << std::hex << regval.dword[0] << "::::";
  ADDRINT value;
  for(int i = 0; i <= 10; i++) {
    ADDRINT *op2 = (ADDRINT *)(ip + 11474 + i*4);
    PIN_SafeCopy(&value, op2, sizeof(ADDRINT));
    outFile << (value & 0xffffffff) << " ";
  }
  outFile << endl;
}
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-finals-2021/reverse/control/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-finals-2021/reverse/control/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
