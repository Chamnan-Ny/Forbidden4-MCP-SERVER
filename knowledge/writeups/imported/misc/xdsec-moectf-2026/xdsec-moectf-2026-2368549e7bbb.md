# 2B 小模型

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D0D2FE3C7C84C75`
> Repository: XDSEC/MoeCTF_2026
> Original path: writeups/Lo4pca/Reverse.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/Lo4pca/Reverse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

Public moectf 2026 write-up for 2B 小模型.

## Concept

Reproduce the documented solution for 2B 小模型 and recover the flag.

## Objective

Reproduce the documented solution for 2B 小模型 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
from z3 import *
import struct

# Layer 1: FUN_140002030(0x140003030, 0x140003000, ...)
#   W1: 12x12 ints (32-bit signed) at 0x140003030
#   b1: 12 ints (32-bit signed) at 0x140003000
# Layer 2: FUN_140002030(0x1400032a0, 0x140003270, ...)
#   W2: 12x12 ints at 0x1400032a0
#   b2: 12 ints at 0x140003270
# Layer 3: FUN_140002030(0x140003510, 0x1400034e0, ...)
#   W3: 12x12 ints at 0x140003510
#   b3: 12 ints at 0x1400034e0
# Final Layer: weights at DAT_140005100 (30x12 longlongs)
#              bias at DAT_140005010 (30 longlongs)

W1 = [[0]*12 for _ in range(12)]   # 12x12 ints
b1 = [0]*12                        # 12 ints

W2 = [[0]*12 for _ in range(12)]   # 12x12 ints
b2 = [0]*12                        # 12 ints

W3 = [[0]*12 for _ in range(12)]   # 12x12 ints
b3 = [0]*12                        # 12 ints

W4 = [[0]*12 for _ in range(30)]   # 30x12 longlongs
b4 = [0]*30                        # 30 longlongs

def unpack_at(fp,offset,cnt):
    fp.seek(offset)
    return struct.unpack('= 0, xi = 0x20, yi <= 0x7e)

flag_start = "<REDACTED_FLAG>'))

if s.check() == sat:
    m = s.model()
    inp = [m[xi].as_long() for xi in x]
    print("Found input:", inp)
    out_vals = [m.evaluate(yi).as_long() for yi in y]
    print("Output bytes:", out_vals)
    print("Output string:", ''.join(chr(c) for c in out_vals))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
while s.check() == sat:
    m = s.model()
    inp = [m[x[i]].as_long() for i in range(12)]
    out_vals = [m.evaluate(y[i]).as_long() for i in range(30)]
    out_str = ''.join(chr(c) for c in out_vals)
    print("input:", inp)
    print("output:", out_str)
    s.add(Or([x[i] != inp[i] for i in range(12)]))
```

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `writeups/Lo4pca/Reverse.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/writeups/Lo4pca/Reverse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
