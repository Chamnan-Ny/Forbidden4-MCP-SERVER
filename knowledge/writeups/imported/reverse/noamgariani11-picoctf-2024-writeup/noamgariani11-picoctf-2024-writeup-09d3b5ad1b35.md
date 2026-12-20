# Classic Crackme 0x100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E46C94150D065129`
> Repository: noamgariani11/picoCTF-2024-Writeup
> Original path: Reverse Engineering/Classic-Crackme-0x100.md
> Source: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/Classic-Crackme-0x100.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

A classic Crackme. Find the password, get the flag! Binary can be downloaded here. Crack the Binary file locally and recover the password. Use the same password on the server to get the flag! Access the server using nc titan.picoctf.net 56916

## Concept

A classic Crackme. Find the password, get the flag! Binary can be downloaded here. Crack the Binary file locally and recover the password. Use the same password on the server to get the flag! Access the server using nc titan.picoctf.net 56916

## Objective

Reproduce the documented solution for Classic Crackme 0x100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

wget, netcat, python, gdb, objdump, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
undefined8 main(void)

{
  int iVar1;
  size_t sVar2;
  char local_a8 [64];
  undefined8 local_68;
  undefined8 local_60;
  undefined8 local_58;
  undefined8 local_50;
  undefined8 local_48;
  undefined7 local_40;
  undefined4 uStack_39;
  uint local_2c;
  uint local_28;
  char local_21;
  uint local_20;
  uint local_1c;
  uint local_18;
  int local_14;
  int local_10;
  int local_c;
  
  local_68 = 0x676d76727970786c;
  local_60 = 0x7672657270697564;
  local_58 = 0x727166766b716f6d;
  local_50 = 0x6575717670716c62;
  local_48 = 0x796771706d7a7565;
  local_40 = 0x73687478726963;
  uStack_39 = 0x77616a;
  setvbuf(stdout,(char *)0x0,2,0);
  printf("Enter the secret password: ");
  __isoc99_scanf(&DAT_00402024,local_a8);
  local_c = 0;
  sVar2 = strlen((char *)&local_68);
  local_14 = (int)sVar2;
  local_18 = 0x55;
  local_1c = 0x33;
  local_20 = 0xf;
  local_21 = 'a';
  for (; local_c > 1 & local_18) + (local_10 % 0xff & local_18);
      local_2c = ((int)local_28 >> 2 & local_1c) + (local_1c & local_28);
      iVar1 = ((int)local_2c >> 4 & local_20)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
c = "lxpyrvmgduiprervmoqkvfqrblqpvqueeuzmpqgycirxthsjaw"
p = ['' for _ in c]

for i in range(3):
    for j in range(len(c)):
        v7 = (85 & (j % 255)) + (85 & ((j % 255) >> 1))
        v6 = (v7 & 51) + (51 & (v7 >> 2))
        x = (ord(c[j]) - 97) % 26
        y = (x - ((v6 & 15) + (15 & (v6 >> 4)))) % 26
        p[j] = chr(y + 97)

    c = ''.join(p)

print(c)

## Source

- Repository: `noamgariani11/picoCTF-2024-Writeup`
- Path: `Reverse Engineering/Classic-Crackme-0x100.md`
- Commit: `a693f833275eb3afb8d272c3304d3f130d3f65da`
- URL: https://github.com/noamgariani11/picoCTF-2024-Writeup/blob/a693f833275eb3afb8d272c3304d3f130d3f65da/Reverse%20Engineering/Classic-Crackme-0x100.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
