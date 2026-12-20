# binding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-931893B0F9624D8E`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/binding/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/binding/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "" The file binding was provided.

## Concept

Description: "" The file binding was provided.

## Objective

Reproduce the documented solution for binding and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Tools

gdb, file, ghidra, z3

## Phases

### analysis: Writeup

The elf is a flag checker, but trying to follow the execution flow dynamically using gdb or statically using ghidra show broken assembly instructions in the section where the flag checking logic should be. There's a lot of obfuscation methods that lead to broken instructions, such as self modifying code or inserting bad instructions that will never execute... But the technique used here is known as Heaven's Gate where there's transitions from 32bits and 64bits code by changing the processor's mo

```c
ulong UndefinedFunction_00000000(undefined8 *param_1)

{
  byte bVar1;
  byte bVar2;
  uint uVar3;
  long lVar4;
  int iVar5;
  ulong uVar6;
  long lVar7;
  undefined1 auVar8 [16];
  undefined4 uStack_48;
  undefined4 uStack_44;
  undefined4 uStack_40;
  undefined4 uStack_3c;
  undefined8 uStack_38;
  undefined8 uStack_30;
  
  undefined1 auVar1_119 [16];
  undefined1 auVar1_101 [16];
  undefined1 auVar1_184 [16];
  ulong uVar2_184;
  undefined1 auVar3_184 [16];
  undefined1 auVar1_1a4 [16];
  int iVar2_1a4;
  ulong p1_1a4;
  ulong p2_1a4;

  iVar5 = 4;
  do {
    lVar7 = 0;
    do {
      ulong arg1 = *(undefined1 *)((long)param_1 + lVar7);
      ulong arg3 = *(undefined1 *)((long)param_1 + (ulong)((int)lVar7 + 7U & 0x1f));
      ulong arg5 = *(undefined1 *)((long)param_1 + (ulong)((int)lVar7 + 0xdU & 0x1f));
      
      auVar1_119._0_8_ = (arg3 ^ 0x4f) + arg1 ^ arg5 - 0x8b;
      auVar1_119._8_8_ = 0 + 0 + (ulong)CARRY8(arg3 ^ 0x4f,arg1) ^ 0 + -1 + (ulong)(0x8a > 1 | p2_1a4 > 1 ^ auVar1_1a4._8_8_;
        iVar2_1a4 = iVar2_1a4 + -1;
      } while (iVar2_1a4 != 0);
      lVar4 = ~p1_1a4;

      if (lVar4 != *(long *)(lVar7 * 8 + 0xe6)) {
        uVar6 = 0;
        break;
      }
      lVar7 = lVar7 + 1;
    } while (lVar7 != 0x40);
  }
  return uVar6 & 0xffffffff;
}
```

**Expected:** show broken assembly instructions in the section where the flag checking logic should be.

### analysis: Writeup (command 2)

The elf is a flag checker, but trying to follow the execution flow dynamically using gdb or statically using ghidra show broken assembly instructions in the section where the flag checking logic should be. There's a lot of obfuscation methods that lead to broken instructions, such as self modifying code or inserting bad instructions that will never execute... But the technique used here is known as Heaven's Gate where there's transitions from 32bits and 64bits code by changing the processor's mo

```py
import struct
import sys
from z3 import *

arx_encoded = [
    0x2943fb03529daabb,
    0x46c8242505e690d1,
    0xd68ccfb59f19393a,
    0xdfd259c47d9d9f79
]

crc_targets = [
    0xfbd1dae3e8f17a53, 0xf6a3b5c7d1e2f4a6, 0xb7f802659dda81f2, 0xd371f911982dc581,
    0xd694554a8ae0e146, 0x54233a0e12900bef, 0x2185478440da1bf8, 0x6ef004cb3bb503e4,
    0xba8a6d41a4c90f07, 0x465027394b69bc36, 0x7748414a47d6fdb2, 0x4d9b7f8f6ef3f5b9,
    0xae4047e4e1b97fa4, 0x3fb0432fda0c7c40, 0x6667c7b4106ba9d6, 0xd2458fa962119b15,
    0x390974bdc685bb3a, 0xdf37e08d5b0215e0, 0x4438ca48bf11011f, 0xb9d6f688aa8decba,
    0x347b1b99ff9635cf, 0xf5ff2e0edfa6171b, 0xf9b937921c89c77a, 0x6dac9f0235f1e059,
    0x653b5c7d1e2f4a6b, 0x02ee3cc0159ceda5, 0x94937921c89c77af, 0x5edc1400cd361cf4,
    0xf6a3b5c7d1e2f4a6, 0x0cc0c82d22cb80ed, 0x9e6c572f173a60b4, 0x9e6c572f173a60b4
]

target = []
for val in arx_encoded:
    target.extend(struct.pack('= 0x20)
    solver.add(flag_chars[i] > 16) & 0xFF
    target_crc = crc_targets[i]
    
    for c in range(256):
        v = c ^ keystream_byte
        crc = 0xFFFFFFFFFFFFFFFF
        crc ^= v
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0x9A3B5C7D1E2F4A6B
            else:
                crc >>= 1
        crc = (~crc) & 0xFFFFFFFFFFFFFFFF
        
        if crc == target_crc:
            flag_part2 += chr(c)
            break

print(flag_part1 + flag_part2)
```

**Expected:** show broken assembly instructions in the section where the flag checking logic should be.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/binding/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/binding/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
