# optimisedstrcmp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F53360F051DBFCAE`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: rev/optimisedstrcmp/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/rev/optimisedstrcmp/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "NLP?" The file check.nim was provided.

## Concept

Description: "NLP?" The file check.nim was provided.

## Objective

Reproduce the documented solution for optimisedstrcmp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, file, z3

## Phases

### analysis: Writeup

check.nim is a flag checker that verifies the input using multiple non-linear equations involving binary operations, such as flag[10] + flag[11] == 198. To reverse this checker, we need to reconstruct the non-linear system and solve it using the Z3 solver.

```python
from z3 import *

flag = [BitVec(f'c{i}', 8) for i in range(20)]
s = Solver()

for c in flag:
    s.add(c >= 32, c <= 126)

s.add(flag[10] + flag[11] == 198)
s.add(flag[12] * flag[2] == 9213)
s.add(flag[3] + flag[18] == 172)
s.add(flag[5] | flag[7] == 127)
s.add(flag[10] * flag[8] == 9310)
s.add(flag[11] * flag[7] == 12051)
s.add(flag[16] + flag[4] == 118)
s.add(flag[1] + flag[17] == 192)
s.add(flag[6] * flag[15] == 11172)
s.add(flag[3] + flag[14] == 169)
s.add(flag[10] + flag[16] == 146)
s.add(flag[19] * flag[18] == 12875)
s.add(flag[16] ^ flag[12] == 92)
s.add(flag[17] ^ flag[15] == 16)
s.add(flag[6] + flag[5] == 237)
s.add(flag[19] + flag[2] == 208)
s.add(flag[6] ^ flag[19] == 15)
s.add(flag[18] + flag[4] == 170)
s.add(flag[10] * flag[7] == 11115)
s.add(flag[5] | flag[9] == 123)
s.add(flag[8] * flag[17] == 11172)
s.add(flag[2] & flag[15] == 66)
s.add(flag[14] * flag[0] == 7300)
s.add(flag[13] | flag[15] == 115)
s.add(flag[6] ^ flag[12] == 29)
s.add(flag[1] | flag[16] == 127)
s.add(flag[18] * flag[5] == 12669)
s.add(flag[6] & flag[14] == 96)
s.add(flag[0] & flag[15] == 64)
s.add(flag[14] + flag[9] == 151)
s.add(flag[17] & flag[14] == 96)
s.add(flag[17] * flag[10] == 10830)
s.add(flag[1] * flag[0] == 5694)
s.add(flag[9] * flag[14] == 5100)
s.add(flag[10] | flag[17] == 127)
s.add(flag[10] & flag[14] == 68)
s.add(flag[19] + flag[5] == 248)
s.add(flag[4] ^ flag[17] == 49)
s.add(flag[15] * flag[16] == 4998)
s.add(flag[5] + flag[6] == 237)

if s.check() == sat:
    m = s.model()
    res = ''.join(chr(m[c].as_long()) for c in flag)
    print("Flag:", res)
else:
    print("No solution found")
```

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `rev/optimisedstrcmp/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/rev/optimisedstrcmp/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
