# classic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5B39F5E6D60352F`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: rev/classic/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/classic/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "not the most realistic context ik" The file classic was provided.

## Concept

Description: "not the most realistic context ik" The file classic was provided.

## Objective

Reproduce the documented solution for classic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, file, z3

## Phases

### analysis: Writeup

This challenges gives a upx packed ELF, that uses a transform function with operations easily reversible by Z3:

```python
from z3 import *

target = [ 
    0x5aa474aa, 0xd6b935e4, 0x48139108, 0x60b3ffec, 0xe3901c2, 0xd3714ced, 0x8e57e039 
]

s = Solver()

inp = [BitVec(f'inp_{i}', 8) for i in range(26)]

inp_padded = inp + [BitVecVal(0, 8), BitVecVal(0, 8)]

w = [
    Concat(inp_padded[3], inp_padded[2], inp_padded[1], inp_padded[0]),
    Concat(inp_padded[7], inp_padded[6], inp_padded[5], inp_padded[4]),
    Concat(inp_padded[11], inp_padded[10], inp_padded[9], inp_padded[8]),
    Concat(inp_padded[15], inp_padded[14], inp_padded[13], inp_padded[12]),
    Concat(inp_padded[19], inp_padded[18], inp_padded[17], inp_padded[16]),
    Concat(inp_padded[23], inp_padded[22], inp_padded[21], inp_padded[20]),
    Concat(inp_padded[27], inp_padded[26], inp_padded[25], inp_padded[24])
]

v = [BitVec(f'v_{i}', 32) for i in range(7)]

s.add(v[0] == (w[0] * 0x811C9DC5) ^ RotateLeft(w[1], 5) + 0x12345678)
s.add(v[1] == (w[1] * 0x01000193) ^ RotateLeft(w[2], 7) + 0x87654321)
s.add(v[2] == (w[2] * 0x19F61015) ^ RotateLeft(w[3], 9) + 0xABCDEF01)
s.add(v[3] == (w[3] * 0x1000003B) ^ RotateLeft(w[4], 11) + 0xFEDCBA98)
s.add(v[4] == (w[4] * 0x41C64E6D) ^ RotateLeft(w[5], 13) + 0xCAFEBABE)
s.add(v[5] == (w[5] * 0x343FD551) ^ RotateLeft(w[6], 15) + 0xDEADBEEF)
s.add(v[6] == (w[6] * 0x9E3779B9) ^ RotateLeft(w[0], 17) + 0x45678901)

v_final = [BitVec(f'vf_{i}', 32) for i in range(7)]

s.add(v_final[0] == (v[0] + v[3]) ^ (v[1] * 0xED5A9641))
s.add(v_final[1] == (v[1] + v[4]) ^ (v[2] * 0xF6534529))
s.add(v_final[2] == (v[2] + v[5]) ^ (v[3] * 0xC1337C0D))
s.add(v_final[3] == (v[3] + v[6]) ^ (v[4] * 0xACEB00DA))
s.add(v_final[4] == (v[4] + v[0]) ^ (v[5] * 0x98765433))
s.add(v_final[5] == (v[5] + v[1]) ^ (v[6] * 0x42424243))
s.add(v_final[6] == (v[6] + v[2]) ^ (v[0] * 0xDEADBEEB))

for i in range(7):
    s.add(v_final[i] == target[i])

s.add(inp[0] == ord('I'))
s.add(inp[1] == ord('N'))
s.add(inp[2] == ord('S'))
s.add(inp[3] == ord('E'))
s.add(inp[4] == ord('C'))
s.add(inp[5] == ord('{'))
s.add(inp[25] == ord('}'))

for i in range(6, 25):
    s.add(inp[i] >= 32)
    s.add(inp[i] <= 126)

if s.check() == sat:
    m = s.model()
    flag = b""
    for i in range(26):
        flag += bytes([m[inp[i]].as_long()])
    print(f"Flag: {flag.decode('ascii')}")
else:
    print("Unsat")
```

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `rev/classic/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/rev/classic/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
