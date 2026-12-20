# KingMaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4A49854BB794B3A`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/codegate-2019-quals/KingMaker/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/codegate-2019-quals/KingMaker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for KingMaker.

## Concept

Reproduce the documented solution for KingMaker and recover the flag.

## Objective

Reproduce the documented solution for KingMaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
KingMaker
nc {target_ip} 13152

Download

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
__isoc99_scanf("%d", &input);
  printf("\x1B[H\x1B[J");
  if ( input == 1 )
  {
    game_1();
  }
  else
  {
    if ( input != 2 )
      checkWinLose("SYSTEM : Choose wrong choice!", 0);
    lookAround();
  }
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
__int64 __fastcall game_1_()
{
  __int64 v1; // rsi
  char key; // [rsp+0h] [rbp-10h]
  unsigned __int64 cookie; // [rsp+8h] [rbp-8h]

  cookie = __readfsqword(0x28u);
  // blah blah
  __isoc99_scanf("%s", &key);
  printf("\x1B[H\x1B[J", &key);
  if ( !(unsigned int)checkKey(&key, 1u, 5u) )
    checkWinLose("King : Wrong! Don't you want to be a king?", 0);
  v1 = (unsigned int)dword_6070A8;
  xorBuffer(&part1_crypted, dword_6070A8, &key);
  ((void (__fastcall *)(char *, __int64))part1_crypted)(&key, v1);
  return __readfsqword(0x28u) ^ cookie;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
_BOOL8 __fastcall checkKey(const char *key, unsigned int keyid, unsigned int keylen)
{
  signed int n; // ST00_4
  FILE *stream; // ST18_8
  char s; // [rsp+20h] [rbp-30h]
  char correctKey; // [rsp+30h] [rbp-20h]
  unsigned __int64 cookie; // [rsp+48h] [rbp-8h]

  n = keylen;
  cookie = __readfsqword(0x28u);
  sprintf(&s, "key%d", keyid);
  stream = fopen(&s, "r");
  fgets(&correctKey, n, stream);
  return strncmp(&correctKey, key, n) == 0;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
Offset(h) 00 01 02 03 04 05 06 07 08 09 0A 0B 0C 0D 0E 0F

00003410                                         39 07 FF
00003420  D6 24 CC 9A 13 24 C6 0B DB 08 07 FD 37 49 67 76
00003430  33 6C 07 FF 76 94 7E B6 8C 84 16 36 33 84 B4 A0
00003440  CC 93 F0 7E 69 2C 4F 9E C2 BA B0 89 8C 04 15 36
00003450  33 84 A8 A0 CC 93 F0 CC 65 2C 4F 9E EE BA B0 89
00003460  8C AF 19 36 33 84 9C A0 CC 93 07 FB 76 98 07 FF
00003470  F5 D3 00 4F 73 6C F7 76 33 6C 4F 9E 63 B8 B0 89
00003480  8C 3E 76 36 33 D4 4F 76 33 6C A7 97 E0 93 B0 FD
00003490  76 98 CC 8E 32 19 6B FD 36 7F 73 56 33 24 C4 23
000034A0  DB E5 89 C9 3C 5F 0F 76 DB 60 99 89 CC

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
55                      push   rbp
48 89 e5                mov    rbp,rsp
48 83 ec ??             sub    rsp,0x??
?? ?? ?? ??             
64 48 8b 04 25 28 00    mov    rax,QWORD PTR fs:0x28

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/codegate-2019-quals/KingMaker/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/codegate-2019-quals/KingMaker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
