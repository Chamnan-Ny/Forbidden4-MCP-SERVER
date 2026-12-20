# Death of Firstborn Son

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E225256E51F42BCD`
> Repository: Dvd848/CTFs
> Original path: 2023_BasmachAlpha/10_Death_of_firstborn_son.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_BasmachAlpha/10_Death_of_firstborn_son.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 BasmachAlpha
**Difficulty:** 

## Description

“Then Moses said, ‘Thus says the Lord: “About midnight I will go out into the midst of Egypt; and all the firstborn in the land of Egypt shall die, from the firstborn of Pharaoh who sits on his throne, even to the firstborn of the female servant who is behind the hand mill, and all the firstborn of the animals. Then there shall be a great cry throughout all the land of Egypt, such as was not like it before, nor shall be like it again. But against none of the children of Israel shall a dog move its tongue, against man or beast, that you may know that the Lord does make a difference between the Egyptians and Israel”’” (Exodus 11:4-7). You've arrived at the final trial, The one that will ultima

## Concept

“Then Moses said, ‘Thus says the Lord: “About midnight I will go out into the midst of Egypt; and all the firstborn in the land of Egypt shall die, from the firstborn of Pharaoh who sits on his throne, even to the firstborn of the female servant who is behind the hand mill, and all the firstborn of the animals. Then there shall be a great cry throughout all the land of Egypt, such as was not like it before, nor shall be like it again. But against none of the children of Israel shall a dog move its tongue, against man or beast, that you may know that the Lord does make a difference between the Egyptians and Israel”’” (Exodus 11:4-7). You've arrived at the final trial, The one that will ultima

## Objective

Reproduce the documented solution for Death of Firstborn Son and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

Let's run the executable: These days, IDA Freeware comes with a basic cloud decompiler for x32/x64 binaries. Let's see what it produces: So we can see that the program prints the message we saw earlier, character by character. But what's happening to v5 which gets sent to sub_401000 (twice)? That's a total mess. We also see some anti-debug code close to the end. We'd really like to see what the v5 buffer contains after the function completes. So, what we'll do is patch the program to enter an in

```bash
PS E:\CTFs\basmach\Death_of_firstborn_son> & .\firstBornPlague.exe
Welcome!
Before you finish the challenge, find the last flag... goodluck :)

Also, have you painted your doorstep red already?
```

### exploitation: Solution (command 2)

Let's run the executable: These days, IDA Freeware comes with a basic cloud decompiler for x32/x64 binaries. Let's see what it produces: So we can see that the program prints the message we saw earlier, character by character. But what's happening to v5 which gets sent to sub_401000 (twice)? That's a total mess. We also see some anti-debug code close to the end. We'd really like to see what the v5 buffer contains after the function completes. So, what we'll do is patch the program to enter an in

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  unsigned int i; // [esp+8h] [ebp-630h]
  char v5[1316]; // [esp+Ch] [ebp-62Ch] BYREF
  __int16 v6[130]; // [esp+530h] [ebp-108h] BYREF

  qmemcpy(v5, a06636303060636, sizeof(v5));
  qmemcpy(v6, aWelcomeBeforeY, 0x102u);
  for ( i = 0; i < 0x81; ++i )
  {
    putchar((unsigned __int16)v6[i]);
    Sleep(0x32u);
  }
  sub_401000(v5, 658);
  sub_401000(v5, 658);
  return 0;
}
```

### exploitation: Solution (command 3)

Let's run the executable: These days, IDA Freeware comes with a basic cloud decompiler for x32/x64 binaries. Let's see what it produces: So we can see that the program prints the message we saw earlier, character by character. But what's happening to v5 which gets sent to sub_401000 (twice)? That's a total mess. We also see some anti-debug code close to the end. We'd really like to see what the v5 buffer contains after the function completes. So, what we'll do is patch the program to enter an in

```c
int __cdecl sub_401000(int a1, int a2)
{
  int result; // eax
  float v3; // xmm0_4
  float v4; // xmm0_4
  float v5; // xmm0_4
  float v6; // xmm0_4
  float v7; // xmm0_4
  float v8; // xmm0_4
  float v9; // xmm0_4
  float v10; // xmm0_4
  float v11; // xmm0_4
  float v12; // xmm0_4
  __int16 v13[6]; // [esp+4h] [ebp-22C8h]
  int v14; // [esp+10h] [ebp-22BCh]
  int v15; // [esp+14h] [ebp-22B8h]
  float v16; // [esp+18h] [ebp-22B4h]
  int v17; // [esp+1Ch] [ebp-22B0h]
  int v18; // [esp+20h] [ebp-22ACh]
  int v19; // [esp+24h] [ebp-22A8h]
  int v20; // [esp+28h] [ebp-22A4h]
  int v21; // [esp+2Ch] [ebp-22A0h]
  float v22; // [esp+30h] [ebp-229Ch]
  float v23; // [esp+34h] [ebp-2298h]
  float v24; // [esp+38h] [ebp-2294h]
  float v25; // [esp+3Ch] [ebp-2290h]
  float v26; // [esp+40h] [ebp-228Ch]
  float v27; // [esp+44h] [ebp-2288h]
  float v28; // [esp+48h] [ebp-2284h]
  float v29; // [esp+4Ch] [ebp-2280h]
  float v30; // [esp+50h] [ebp-227Ch]
  float v31; // [esp+54h] [ebp-2278h]
  float j; // [esp+58h] [ebp-2274h]
  float i; // [esp+5Ch] [ebp-2270h]
  unsigned int k; // [esp+60h] [ebp-226Ch]
  float v36[1760]; // [esp+68h] [ebp-2264h] BYREF
  char v37[1760]; // [esp+1BE8h] [ebp-6E4h] BYREF

  v13[0] = 111;
  v13[1] = 114;
  v13[2] = 105;
  v13[3] = 116;
  v13[4] = 97;
  v13[5] = 108;
  v18 = 0;
  v17 = 0;
  memset(v37, 32, sizeof(v37));
  result = (int)memset(v36, 0, sizeof(v36));
  for ( i = 0.0; i  0 && v20 > 0 && v20  v36[v19] )
        {
          v36[v19] = v25;
          if ( v15 BeingDebugged )
      ExitProcess(1u);
    if ( *(_WORD *)(a1 + 2 * k) != 32 )
      *(_WORD *)(a1 + 2 * k) ^= v13[k % 6];
    result = k + 1;
  }
  return result;
}
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_BasmachAlpha/10_Death_of_firstborn_son.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_BasmachAlpha/10_Death_of_firstborn_son.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
