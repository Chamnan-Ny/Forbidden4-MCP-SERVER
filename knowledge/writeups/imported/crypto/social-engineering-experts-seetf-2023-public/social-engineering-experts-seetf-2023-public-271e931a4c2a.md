# solve non neutrality

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D99B178A4F98C994`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/non-neutrality/solve/solve_non_neutrality.py
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/non-neutrality/solve/solve_non_neutrality.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Counter({1: 34422, 0: 31114}) means the flag has an even number of set bits

## Concept

Counter({1: 34422, 0: 31114}) means the flag has an even number of set bits

## Objective

Use the documented solve non neutrality script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve non neutrality
- crypto

## Tools

pwntools

## Phases

### analysis: Review the documented script

Counter({1: 34422, 0: 31114}) means the flag has an even number of set bits

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve non neutrality

Run the documented solve non neutrality script with challenge-specific values.

```python
from collections import Counter
from pwn import bits, unbits
from math import inf, log, comb
from functools import cache

def cmb(x,y): return 0 if y > (LEN - 1 - i)) & 1

arr = [int(x) for x in open('nn_out.txt').readlines()]
print(Counter(bin(x).count('1')%2 for x in arr))
# Counter({1: 34422, 0: 31114})
# means the flag has an even number of set bits

arr = [x for x in arr if bin(x).count('1')%2 == 0]
LEN = max(arr).bit_length()
assert LEN == 272

template = [None] * LEN
template[::8] = [0] * (LEN//8)
template[:32] = bits(b'SEE{')
template[-8:] = bits(b'}')

while True:
    tmp = [0] * LEN
    nones = [i for i in range(LEN) if template[i] is None]
    if len(nones) == 0: break
    for x in (arr):
        c1 = sum([getbit(x,i)^v for i,v in enumerate(template) if v is not None])
        c0 = LEN - len(nones) - c1
        a = LEN//2 - c0
        b = LEN//2 - c1
        d = lu(a-1,b) - lu(a,b-1)
        for i in nones:
            if getbit(x, i): tmp[i] += d
            else: tmp[i] -= d
    win = sorted((-abs(tmp[i]),i,~~(tmp[i]>0)) for i in nones)[:10]
    for _,i,v in win:
        template[i] = v
    print(win[-1], unbits([~~(tmp[i]>0) if x is None else x for i,x in enumerate(template)]))
    
# in this case we end with b'<REDACTED_FLAG>' which as one bit of error
# the intended flag is <REDACTED_FLAG>
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/non-neutrality/solve/solve_non_neutrality.py`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/non-neutrality/solve/solve_non_neutrality.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
