# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B553447C27A3BF7`
> Repository: Nu1LCTF/n1ctf-2020
> Original path: RE/n1vault/WriteUp/solution/solve.py
> Source: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/RE/n1vault/WriteUp/solution/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** N 1 CTF 2020
**Difficulty:** 

## Description

Check crcollider.py at: https://github.com/yype/crcollider # even bytes in the last 25 bytes

## Concept

Check crcollider.py at: https://github.com/yype/crcollider # even bytes in the last 25 bytes

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- reverse_engineering

## Phases

### analysis: Review the documented script

Check crcollider.py at: https://github.com/yype/crcollider # even bytes in the last 25 bytes

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
import random

# Check crcollider.py at: https://github.com/yype/crcollider
from crcollider import collcrc

from crc_funcs import crc64, crc32

def crc96(m):
    return (crc32(m) << 64) + crc64(m)

def solve_chal():
    with open('credential.png', 'rb') as f:
        org_img = f.read()

    rg = list(range(len(org_img)*8))
    available_bits = []
    for i in range(12):
        # even bytes in the last 25 bytes
        available_bits += rg[len(rg)-16*i-16:len(rg)-16*i-8]

    sol_num, sols = collcrc(crc96, 96, org_img, available_bits, 0x0)
    
    print(f'{sol_num} solution(s) found')

    for i, each in enumerate(sols):
        file_out = f'credential_sol{i}.png'
        print(f'Outputting sol{i} to {file_out}...')
        with open(file_out, 'wb') as f:
            f.write(each)

if __name__ == '__main__':
    solve_chal()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nu1LCTF/n1ctf-2020`
- Path: `RE/n1vault/WriteUp/solution/solve.py`
- Commit: `f94ed856f201171b6e9978b3b22a087a7b3e744e`
- URL: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/RE/n1vault/WriteUp/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
