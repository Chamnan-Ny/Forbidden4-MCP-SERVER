# Wordle Boy Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F7A929C165DE9EA`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: rev/wordle_boy/solution/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/wordle_boy/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

Public nitectf 2025 write-up for Wordle Boy Solution.

## Concept

Public nitectf 2025 write-up for Wordle Boy Solution.

## Objective

Reproduce the documented solution for Wordle Boy Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, ghidra, radare2, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
void FUN_2c42(void)
{
  byte bVar1;
  char cVar2;
  undefined2 uVar3;
  undefined *puVar4;

  FUN_33c0(0xff47,&DAT_c16b);
  do {
    while( true ) {
      while( true ) {
        FUN_0ea0();
        cVar2 = FUN_0f5a();
        FUN_412d(&DAT_9800,0,0x400);
        uVar3 = 0;
        FUN_36e4();
        bVar1 = LCDC;
        LCDC = bVar1 | 0x80;
        FUN_01bd(uVar3);
        FUN_36a3();
        FUN_3686(&UNK_417d);
        if (cVar2 != '\0') break;
        FUN_0ef6("GAME OVER - ROUND 1");
      }
    //rest of main
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
undefined2 FUN_0986(void)

{
  int iVar1;
  undefined2 extraout_DE;
  undefined1 auStack_6 [6];

  FUN_0541(auStack_6);
  iVar1 = 0;
  while( true ) {
    if (0xd3 > 8) == '\0' && (char)extraout_DE == '\0') break;
    iVar1 = iVar1 + 1;
  }
  return 1;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
byte FUN_0541(int param_1,int param_2)

{
  byte *pbVar1;
  byte bVar2;
  byte bVar3;
  char extraout_C;
  char extraout_C_00;
  char extraout_C_01;
  char extraout_C_02;
  char extraout_C_03;
  char extraout_C_04;
  undefined1 uVar4;
  undefined1 extraout_D;
  undefined1 extraout_D_00;
  undefined1 extraout_D_01;
  byte local_1;

  local_1 = 0;
  while( true ) {
    bVar2 = *(byte *)((uint)local_1 + param_2);
    pbVar1 = (byte *)((uint)local_1 + param_1);
    bVar3 = bVar2;
    if (bVar2 == 0) break;
    bVar3 = local_1 - 5;
    if (4 < local_1) break;
    uVar4 = (&DAT_c16b)[local_1 & 3];
    if ((bVar2 < 0x41) || (0x5a < bVar2)) {
      if ((bVar2 < 0x61) || (0x7a < bVar2)) {
        if ((bVar2 < 0x30) || (0x39 < bVar2)) {
          *pbVar1 = bVar2;
        }
        else {
          FUN_3323(uVar4,0xc10a);
          FUN_3323((bVar2 - 0x30) + extraout_C_03,CONCAT11(extraout_D_01,10));
          *pbVar1 = extraout_C_04 + 0x30;
        }
      }
      else {
        FUN_3323(uVar4,0xc11a);
        FUN_3323(bVar2 + 0x9f + extraout_C_01,CONCAT11(extraout_D_00,0x1a));
        *pbVar1 = extraout_C_02 + 0x61;
      }
    }
    else {
      FUN_3323(uVar4,0xc11a);
      FUN_3323(bVar2 + 0xbf + extraout_C,CONCAT11(extraout_D,0x1a));
      *pbVar1 = extraout_C_00 + 0x41;
    }
    local_1 = local_1 + 1;
  }
  *pbVar1 = 0;
  return bVar3;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def decrypt_word(enc_word, key):
    k = list(key)
    out_chars = []
    for i, ch in enumerate(enc_word):
        kb = k[i % len(k)]
        if 'A' <= ch <= 'Z':
            shift = kb % 26
            plain = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
        elif 'a' <= ch <= 'z':
            shift = kb % 26
            plain = chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        elif '0' <= ch <= '9':
            shift = kb % 10
            plain = chr((ord(ch) - ord('0') - shift) % 10 + ord('0'))
        else:
            plain = ch
        out_chars.append(plain)
    return "".join(out_chars)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
if ((char)((uint)uVar9 >> 8) != '\0' || (char)uVar9 != '\0') {
    input_buffer = input_buffer ^ 0x13;
    DAT_c0b7 = DAT_c0b7 ^ 0x25;
    DAT_c0b5 = DAT_c0b5 ^ 1;
    for (bVar3 = 0; bVar3 < 2; bVar3 = bVar3 + 1) {
    uVar6 = (&input_buffer)[bVar3];
    puVar8 = (undefined1 *)CONCAT11((0x4c < (byte)(-bVar3 + 4)) + -0x40,-bVar3 + -0x49);
    (&input_buffer)[bVar3] = *puVar8;
    *puVar8 = uVar6;
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
local_c._0_1_ = local_4a;
  local_c._1_1_ = 0;
  local_a = 0;
  local_6._0_1_ = 0;
  local_6._1_1_ = 0;
  cVar8 = '\x18';
  do {
    uVar7 = local_a;
    bVar11 = (byte)local_c >> 7;
    local_c._0_1_ = (byte)local_c > 7;
    local_c._1_1_ = local_c._1_1_ > 7;
    local_11 = local_a._1_1_ > 7;
    local_a._0_2_ = CONCAT11(local_11,local_12);
    local_a._2_1_ = SUB41(uVar7,2);
    bVar9 = local_a._2_1_ >> 7;
    bVar11 = local_a._2_1_ > 7;
    bVar9 = local_a._3_1_ > 7;
    local_6._0_1_ = (byte)local_6 << 1 | bVar10;
    local_6._1_1_ = local_6._1_1_ << 1 | bVar12;
    cVar8 = cVar8 + -1;
  } while (cVar8 != '\0');
  local_14 = (byte)local_c ^ 0xab;
  local_13 = local_c._1_1_ ^ 0x15;
  local_12 = local_12 ^ 0x2d;
  local_11 = local_11 ^ 0x3f;
  if (((((local_14 != (byte)(local_27 + 0x39)) || (local_13 != (byte)((0xc6 < local_27) + 0x15U) ))
       || (local_12 != 0x2d)) || ((local_11 != 0x4a || (bVar11 != 0)))) ||
     ((bVar9 != 0 || (((byte)local_6 != 0 || (local_6._1_1_ != 0)))))) {
    DAT_c16a = 0;
  }
```

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `rev/wordle_boy/solution/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/rev/wordle_boy/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
