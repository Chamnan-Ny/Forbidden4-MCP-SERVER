# sprint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C26BFB08B3ED505B`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/GoogleCTF-2020/sprint/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/sprint/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** 2020
**Difficulty:** 

## Description

Public 2020 write-up for sprint.

## Concept

Reproduce the documented solution for sprint and recover the flag.

## Objective

Reproduce the documented solution for sprint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  char *pc; // [rsp+40h] [rbp-90h]
  char *r1; // [rsp+48h] [rbp-88h]
  __int64 r2; // [rsp+50h] [rbp-80h]
  __int64 r3; // [rsp+58h] [rbp-78h]
  __int64 r4; // [rsp+60h] [rbp-70h]
  __int64 r5; // [rsp+68h] [rbp-68h]
  __int64 r6; // [rsp+70h] [rbp-60h]
  __int64 r7; // [rsp+78h] [rbp-58h]
  __int64 r8_; // [rsp+80h] [rbp-50h]
  __int64 r9_; // [rsp+88h] [rbp-48h]
  char *mem; // [rsp+98h] [rbp-38h]

  mem = (char *)mmap((void *)0x4000000, 0x4000000uLL, 3, 0x22, -1, 0LL);
  memcpy(mem, fmtStrArr, 0xF134uLL); // map virtual machine's code and data
  r2 = 0LL;
  r3 = 0LL;
  r4 = 0LL;
  r5 = 0LL;
  r6 = 0LL;
  r7 = 0LL;
  r8_ = 0LL;
  r9_ = 0LL;
  pc = mem;
  r1 = mem;
  puts("Input password:");
  __isoc99_scanf("%255s", mem + 0xE000);
  while ( pc != mem + 0xFFFE )
    sprintf(
      (char *)0x6000000,
      pc,
      &nullstr,
      0LL,
      &pc,
      0x6000000LL,
      *(unsigned __int16 *)r1,
      r1,
      &r1,
      r2,
      &r2,
      r3,
      &r3,
      r4,
      &r4,
      r5,
      &r5,
      r6,
      &r6,
      r7,
      &r7,
      r8_,
      &r8_,
      r9_,
      &r9_);
  if ( *((_WORD *)mem + 0x7400) )
    printf("Flag: %s\n", mem + 0xE800);
  return 0;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
.rodata:0000000000002020 M               db '%1$00038s%3$hn%1$65498s%1$28672s%9$hn',0
.rodata:0000000000002020                                         ; DATA XREF: main+46↑o
.rodata:0000000000002046 a100074s3Hn1654 db '%1$00074s%3$hn%1$65462s%1$*8$s%7$hn',0
.rodata:000000000000206A a100108s3Hn1654 db '%1$00108s%3$hn%1$65428s%1$1s%6$hn',0
.rodata:000000000000208C a100149s3Hn1653 db '%1$00149s%3$hn%1$65387s%1$*8$s%1$2s%7$hn',0
.rodata:00000000000020B5 a100183s3Hn1653 db '%1$00183s%3$hn%1$65353s%1$1s%6$hn',0
.rodata:00000000000020D7 a100218s3Hn1653 db '%1$00218s%3$hn%1$65318s%1$2s%11$hn',0
.rodata:00000000000020FA a100264s3Hn1652 db '%1$00264s%3$hn%1$65272s%1$*10$s%1$*10$s%17$hn',0
.rodata:0000000000002128 a100310s3Hn1652 db '%1$00310s%3$hn%1$65226s%1$28672s%1$*16$s%7$hn',0
.rodata:0000000000002156 a100347s3Hn1651 db '%1$00347s%3$hn%1$65189s%1$*5$s%15$hn',0
.rodata:000000000000217B a14C100419s2C4S db '%14$c%1$00419s%2$c%4$s%1$65499s%3$hn',0
.rodata:00000000000021A0 a100430s3Hn1651 db '%1$00430s%3$hn%1$65106s%1$*10$s%1$*10$s%13$hn',0
.rodata:00000000000021CE a100468s3Hn1650 db '%1$00468s%3$hn%1$65068s%1$65519s%7$hn',0
.rodata:00000000000021F4 a100505s3Hn1650 db '%1$00505s%3$hn%1$65031s

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
(0, 'pc=38; r2=28672;')
(38, 'pc=74; r1=r2;')
(74, 'pc=108; *r1=1;')
(108, 'pc=149; r1=r2+2;')
(149, 'pc=183; *r1=1;')
(183, 'pc=218; r3=2;')
(218, 'pc=264; r6=r3+r3;')
(264, 'pc=310; r1=r6+28672;')
(310, 'pc=347; r5=*r1;')
(347, 'pc=(r5?420:0)+384;')
(384, 'pc=430; r4=r3+r3;')
(430, 'pc=468; r1=-17;')
(468, 'pc=505; *r1=r4;')
(505, 'pc=543; r1=-16;')
(543, 'pc=580; r5=*r1;')
(580, 'pc=(r5?187:0)+617;')
(617, 'pc=663; r6=r4+r4;')
(663, 'pc=709; r1=r6+28672;')
(709, 'pc=743; *r1=1;')
(743, 'pc=789; r4=r4+r3;')
(789, 'pc=430;')
(804, 'pc=847; r3=r3+1;')
(847, 'pc=(r3?-666:0)+884;')
(884, 'pc=922; r2=-8192;')
(922, 'pc=957; r3=0;')
(957, 'pc=993; r1=r2;')
(993, 'pc=1030; r4=*r1;')
(1030, 'pc=(r4?15:0)+1067;')
(1067, 'pc=1185;')
(1082, 'pc=1129; r3=r3-1;')
(1129, 'pc=1170; r2=r2+1;')
(1170, 'pc=957;')
(1185, 'pc=1232; r6=r3+254;')
(1232, 'pc=(r6?15:0)+1269;')
(1269, 'pc=1334;')
(1284, 'pc=1319; r9=5;')
(1319, 'pc=5081;')
(1334, 'pc=1368; r2=0;')
(1368, 'pc=1403; r3=0;')
(1403, 'pc=1441; r1=-3840;')
(1441, 'pc=1478; r4=*r1;')
(1478, 'pc=1513; r5=1;')
(1513, 'pc=1548; r9=0;')
(1548, 'pc=1593; r1=r2-8192;')
(1593, 'pc=1630; r6=*r1;')
(1630, 'pc=(r6?15:0)+1667;')
(1667, 'pc=3479;')
(1682,

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
loc_108:
xor eax, eax ; clear accumulator
add rax, r8 ; acc += r8
add rax, 2 ; acc += 2
mov rdi, rax ; r1 = acc
mov rbx, 108 ; debugging comment label, this code was transpiled from format string at pc=108
nop ; nop so its easier on the eyes in ida lmao

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
__int64 sub_0()
{
  __int64 v0; // r9
  __int64 i; // r10
  _QWORD *v2; // r8
  __int64 v3; // r9
  __int64 v4; // r8
  __int64 v5; // r9
  __int64 v6; // r10
  __int64 v7; // r11
  __int64 v8; // r12
  __int64 v9; // r12
  __int64 result; // rax
  __int64 v11; // r8
  __int64 v12; // r9
  __int64 v13; // r11
  __int64 v14; // r10
  __int64 v15; // r12

  qword_7000[0] = 1i64;
  *(_QWORD *)((char *)qword_7000 + 2) = 1i64;
  v0 = 2i64;
  do
  {
    if ( !*(_QWORD *)((char *)qword_7000 + 2 * v0) )
    {
      for ( i = 2 * v0; ; i += v0 )
      {
        unk_FFFFFFFFFFFFFFEF = i;
        if ( unk_FFFFFFFFFFFFFFF0 )
          break;
        *(_QWORD *)((char *)qword_7000 + 2 * i) = 1i64;
      }
    }
    ++v0;
  }
  while ( v0 );
  v2 = (_QWORD *)&unk_FFFFFFFFFFFFE000;
  v3 = 0i64;
  while ( *v2 )
  {
    --v3;
    v2 = (_QWORD *)((char *)v2 + 1);
  }
  if ( v3 != -254 )
    goto LABEL_47;
  v4 = 0i64;
  v5 = 0i64;
  v6 = unk_FFFFFFFFFFFFF100;
  v7 = 1i64;
  while ( 1 )
  {
    v8 = *(_QWORD *)(v4 - 0x2000);
    if ( !v8 )
      break;
    ++v4;
    switch ( v8 )
    {
      case 'u':
        v9 = -16i64;
        break;
      case 'r':
        v9 = 1i64;
        break;
      case 'd':
        v9 = 16i64;
        break;
      case 'l':
        v9 = -1i64;
        break;
      default:
        v7 = 0i64;
        v9 = 0i64;
        break;
    }
    v6 += v9;
    unk_FFFFFFFFFFFFFFEF = v6;
    if ( unk_FFFFFFFFFFFFFFF0 )
      return 4i64;
    unk_FFFFFFFFFFFFFFEF = *(_QWORD *)(v6 + 0xFFFFF000);
    unk_FFFFFFFFFFFFFFF0 = 0i64;
    if ( *(_QWORD *)((char *)qword_7000 + 2 * unk_FFFFFFFFFFFFFFEF) )
    {
      v7 = 0i64;
    }
    else if ( !(v6 + *(_QWORD *)(v5 - 0xEFD)) )
    {
      ++v5;
    }
  }
  if ( v7 && v5 == 9 )
  {
    v11 = 0i64;
    v12 = 0i64;
    while ( v11 != 39 )
    {
      v13 = 4i64;
      v14 = 0i64;
      do
      {
        v14 *= 4i64;
        v15 = *(_QWORD *)(v12 - 0x2000);
        if ( *(_QWORD *)(v12 - 0x2000) != 'u' )
        {
          switch ( v15 )
          {
            case 'r':
              ++v14;
              break;
            case 'd':
              v14 += 2i64;
              break;
            case 'l':
              v14 += 3i64;
              break;
            default:
              goto LABEL_47;
          }
        }
        ++v12;
        --v13;
      }
      while ( v13 );
      *(_QWORD *)(v11 - 0x1800) = v14 + *(_QWORD *)(v11 - 0xEF4);
      ++v11;
    }
    result = 0i64;
    unk_FFFFFFFFFFFFE827 = 0i64;
  }
  else
  {
LABEL_47:
    result = 0i64;
    unk_FFFFFFFFFFFFE800 = 0i64;
  }
  return result;
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
if ( *(_QWORD *)((char *)qword_7000 + 2 * unk_FFFFFFFFFFFFFFEF) )
{
  v7 = 0i64;
}
else if ( !(v6 + *(_QWORD *)(v5 - 0xEFD)) )
{
  ++v5;                                     // waypoint hit
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/GoogleCTF-2020/sprint/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/GoogleCTF-2020/sprint/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
