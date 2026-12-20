# highly optimized

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2DE399F5630268E`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: highly-optimized/solve/writeup.md
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/highly-optimized/solve/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

Public uoftctf 2025 chals public write-up for highly optimized.

## Concept

Public uoftctf 2025 chals public write-up for highly optimized.

## Objective

Reproduce the documented solution for highly optimized and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** I will tell you the flag, if you don't mind waiting a few moments...

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
0x0:    push 0xcffb289af4b1d1
0x2:    push 0x83
0x4:    sub
0x5:    push_top
0x6:    push 0x83
0x8:    gt
0x9:    jmp_if_true 0x2
0x11:   putchar

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
import struct

data = bytes.fromhex('0000000000000000d1b1f...')
bytecode = struct.unpack('265Q', data)

flag_chars = []

for i in range(0, len(bytecode) - 1, 12):
    dividend = bytecode[i + 1]
    divisor = bytecode[i + 3]
    remainder = dividend % divisor
    flag_chars.append(chr(remainder))

flag = ''.join(flag_chars)
print(flag)
```

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `highly-optimized/solve/writeup.md`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/highly-optimized/solve/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
