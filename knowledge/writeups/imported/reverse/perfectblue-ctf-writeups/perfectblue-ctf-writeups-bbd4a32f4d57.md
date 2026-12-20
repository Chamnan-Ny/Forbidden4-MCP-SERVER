# 1337

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08D0FB31CA553186`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/csaw-ctf-2018/1337-500/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/csaw-ctf-2018/1337-500/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for 1337.

## Concept

Reproduce the documented solution for 1337 and recover the flag.

## Objective

Reproduce the documented solution for 1337 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void __usercall wow(int a1@)
{
  char *enterPassword; // eax
  unsigned __int64 tmp; // rax
  unsigned int v3; // et0
  unsigned int v4; // et0
  unsigned int v5; // et0
  unsigned int v6; // et0
  char *goal1; // eax
  char *goal2; // eax
  char *goal3; // eax
  char *goal4; // eax
  char *goal1_; // eax
  int memcmpResult; // eax
  char *flagFormat; // eax
  unsigned int v14; // [esp-28h] [ebp-10BE8h]
  int v15; // [esp-24h] [ebp-10BE4h]
  int v16; // [esp-20h] [ebp-10BE0h]
  unsigned int v17; // [esp-1Ch] [ebp-10BDCh]
  int v18; // [esp-18h] [ebp-10BD8h]
  signed int *v19; // [esp-14h] [ebp-10BD4h]
  int *v20; // [esp-10h] [ebp-10BD0h]
  int v21; // [esp-Ch] [ebp-10BCCh]
  _BYTE *v22; // [esp-8h] [ebp-10BC8h]
  signed int v23; // [esp-4h] [ebp-10BC4h]
  char owoWhatsThis[260]; // [esp+Ch] [ebp-10BB4h]
  char goalBuf[28]; // [esp+110h] [ebp-10AB0h]
  _BYTE userInput[25]; // [esp+12Ch] [ebp-10A94h]
  __int64 memmoveSRc; // [esp+148h] [ebp-10A78h]
  char v28; // [esp+150h] [ebp-10A70h]
  unsigned __int64 v29; // [esp+154h] [ebp-10A6Ch]
  unsigned int v30; // [esp+15Ch] [ebp-10A64h]
  int v31; // [esp+160h] [ebp-10A60h]
  __int64 toMemmove; // [esp+164h] [ebp-10A5Ch]
  __int64 ttoMemmove; // [esp+16Ch] [ebp-10A54h]
  __int64 userInput8; // [esp+174h] [ebp-10A4Ch]
  unsigned __int8 *buf1; // [esp+517Ch] [ebp-BA44h]
  unsigned __int8 *buf2; // [esp+5180h] [ebp-BA40h]
  unsigned int biglyREuslto; // [esp+5184h] [ebp-BA3Ch]
  void *WAOW; // [esp+5188h] [ebp-BA38h]
  int a2; // [esp+518Ch] [ebp-BA34h]
  int v40; // [esp+5190h] [ebp-BA30h]
  int userInputLen; // [esp+A994h] [ebp-622Ch]
  _BYTE *userInput1; // [esp+A998h] [ebp-6228h]
  const char *endOfInput; // [esp+A99Ch] [ebp-6224h]
  unsigned int idx; // [esp+A9A0h] [ebp-6220h]
  char *v45; // [esp+A9A4h] [ebp-621Ch]
  char *owo2; // [esp+A9A8h] [ebp-6218h]
  int v47; // [esp+F9ACh] [ebp-1214h]
  int v48; // [esp+F9B0h] [ebp-1210h]
  _BYTE *v49; // [esp+F9B4h] [ebp-120Ch]
  const char *v50; // [esp+F9B8h] [ebp-1208h]
  char cmp1; // [esp+FFBCh] [ebp-C04h]
  char cmp2; // [esp+FFBDh] [ebp-C03h]
  int savedregs; // [esp+10BC0h] [ebp+0h]

  enterPassword = j_decryptString(11);
  printf(enterPassword);
  *userInput = 0;
  *&userInput[4] = 0;
  *&userInput[8] = 0;
  *&userInput[12] = 0;
  *&userInput[16] = 0;
  *&userInput[20] = 0;
  userInput[24] = 0;
  v23 = 25;
  v22 = userInput;
  scanf("%24s", userInput, 25);
  v50 = userInput;
  v49 = &userInput[1];
  v50 += strlen(v50);
  v48 = ++v50 - &userInput[1];
  v47 = v50 - &userInput[1];
  if ( (v50 - &userInput[1]) / 3.0 = endOfInput - &userInput[1] - 7 )
      break;
    userInput8 = 0i64;
    userInput8 = userInput[idx];
    userInput8 |= userInput[idx + 1] > 58;
    if ( v30 < v29 )
    {
      v3 = __readeflags();
      v23 = v3;
      v22 = 0;
      v21 = 0;
      v20 = &savedregs;
      v19 = &v23;
      v18 = a1;
      v17 = v30;
      v16 = 0;
      v15 = 0;
      v4 = __readeflags();
      __writeeflags(v4);
      v5 = __readeflags();
      __writeeflags(v5);
      v6 = __readeflags();
      v14 = v6;
      jmpDst = a1;
      JUMPOUT(__CS__, 5724515);
    }
    v28 = 0;
    memmoveSRc = toMemmove;
    a2 = idx % 7;
    switch ( idx % 7 )
    {
      case 0u:
        goal1 = decryptThaong(37, 24i64);
        *goalBuf = *goal1;
        *&goalBuf[4] = *(goal1 + 1);
        *&goalBuf[8] = *(goal1 + 2);
        *&goalBuf[12] = *(goal1 + 3);
        *&goalBuf[16] = *(goal1 + 4);
        *&goalBuf[20] = *(goal1 + 5);
        break;
      case 1u:
        goal2 = decryptThaong(38, 24i64);
        *goalBuf = *goal2;
        *&goalBuf[4] = *(goal2 + 1);
        *&goalBuf[8] = *(goal2 + 2);
        *&goalBuf[12] = *(goal2 + 3);
        *&goalBuf[16] = *(goal2 + 4);
        *&goalBuf[20] = *(goal2 + 5);
        break;
      case 2u:
        goal3 = decryptThaong(39, 24i64);
        *g
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
STRINGTABLE
LANGUAGE LANG_HEBREW, 0x0
{
  32,   "tRANSLATEmESSAGE"
  34,   "fKQRCVAJoGQQCEG"
  35,   "fMVNgFPHWLStJMGLTP"
  36,   "cAPsMJ@KSpA\\Pe"
  37,   "\xB0u…ו\x08ה\xB9\xBE\x14\x10רD\x7FCר\xB8t„-Fq'ֲ"
  38,   "\xB0u…ו\x08ה\xB9\xBE\x14-ר\x04\x7FEר\xB8t”\xB0Fq7ֲ"
  39,   "\xB0u…ו\x08T\xB9\xBE\x14\x01רD\x7FDר\xB8t”-F\x7F7ֲ"
  42,   "\xB0u…ו\x08ה\xB9\xBED-ר\x04\x7FCר\xB8t”\xB0Fq'ֲ"
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
10 00 74 00 52 00 41 00 4E 00 53 00 4C 00 41 00 
54 00 45 00 6D 00 45 00 53 00 53 00 41 00 47 00 
45 00 00 00 0F 00 66 00 4B 00 51 00 52 00 43 00 
56 00 41 00 4A 00 6F 00 47 00 51 00 51 00 43 00 
45 00 47 00 12 00 66 00 4D 00 56 00 4E 00 67 00 
46 00 50 00 48 00 57 00 4C 00 53 00 74 00 4A 00 
4D 00 47 00 4C 00 54 00 50 00 0E 00 63 00 41 00 
50 00 73 00 4D 00 4A 00 40 00 4B 00 53 00 70 00 
41 00 5C 00 50 00 65 00 18 00 B0 00 75 00 26 20 
D5 05 08 00 D4 05 B9 00 BE 00 14 00 10 00 E8 05 
44 00 7F 00 43 00 E8 05 B8 00 74 00 1E 20 2D 00 
46 00 71 00 93 F8 27 00 B2 05 18 00 B0 00 75 00 
26 20 D5 05 08 00 D4 05 B9 00 BE 00 14 00 2D 00 
E8 05 04 00 7F 00 45 00 E8 05 B8 00 74 00 1D 20 
B0 00 46 00 71 00 93 F8 37 00 B2 05 18 00 B0 00 
75 00 26 20 D5 05 08 00 54 00 B9 00 BE 00 14 00 
01 00 E8 05 44 00 7F 00 44 00 E8 05 B8 00 74 00 
1D 20 2D 00 46 00 7F 00 93 F8 37 00 B2 05 00 00 
00 00 18 00 B0 00 75 00 26 20 D5 05 08 00 D4 05 
B9 00 BE 00 44 00 2D 00 E8 05 04 00 7F 00 43 00 
E8 05 B8 00 74 00 1D 20 B0 00 46 00 71 00 93 F8 
27 00 B2 05 00 00 00 00 00 00 00 00 00 00 
   ^^    ^^    ^^    ^^    ^^    ^^    ^^

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/csaw-ctf-2018/1337-500/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/csaw-ctf-2018/1337-500/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
