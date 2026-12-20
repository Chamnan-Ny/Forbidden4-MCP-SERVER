# count on me 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3ABB506ECC23560`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/csaw-ctf-2019-quals/count-on-me-100/solve.py
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/count-on-me-100/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

proc = remote('localhost', 1337) These are seeds which have collisions in the first 100*3 values seed = 71789 These are the indexes which have collisions block1 = blocks[15][2] block2 = blocks[38][0]

## Concept

proc = remote('localhost', 1337) These are seeds which have collisions in the first 100*3 values seed = 71789 These are the indexes which have collisions block1 = blocks[15][2] block2 = blocks[38][0]

## Objective

Use the documented count on me 100 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- count on me 100
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

proc = remote('localhost', 1337) These are seeds which have collisions in the first 100*3 values seed = 71789 These are the indexes which have collisions block1 = blocks[15][2] block2 = blocks[38][0]

**Expected:** The script's inputs and assumptions match the target.

### exploitation: count on me 100

Run the documented count on me 100 script with challenge-specific values.

```python
from pwn import *

proc = remote("crypto.chal.csaw.io", 1002)
# proc = remote('localhost', 1337)

# These are seeds which have collisions in the first 100*3 values
# seed = 71789
seed = 504551
proc.sendline(str(seed).rjust(16, '0'))

data = proc.recvuntil('Okay bye\n')
data = data[38:-9]

print len(data)

blocks = []

for i in range(0, len(data), 49):
    curr = [data[i:i+16], data[i+16:i+32], data[i+32:i+48]]
    blocks.append(curr)

print len(blocks)

# These are the indexes which have collisions

# block1 = blocks[15][2]
# block2 = blocks[38][0]

block1 = blocks[0][1]
block2 = blocks[97][2]

print repr(block1)
print repr(block2)

# print(xor(xor(block2, 'Encrypted Flag: '), block1))
print(xor(xor(block2, '_0n_m3_l1kE_123}'), block1))

# _0n_m3_l1kE_123}
# <REDACTED_FLAG>
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/csaw-ctf-2019-quals/count-on-me-100/solve.py`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/count-on-me-100/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
