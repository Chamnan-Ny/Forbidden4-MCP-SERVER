# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEB7A0FDB7D9D7A6`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: reverse/magnum-opus/solution/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/magnum-opus/solution/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

## SETUP ### ## LOOP ### ### SOLVE SUDOKU ### # solve the right way #print(actual_solve) #print(b64encode(long_to_bytes(int(''.join([''.join(list(map(str,x))) for x in actual_solve])))).decode()) # adjust the solution for rand() calls

## Concept

## SETUP ### ## LOOP ### ### SOLVE SUDOKU ### # solve the right way #print(actual_solve) #print(b64encode(long_to_bytes(int(''.join([''.join(list(map(str,x))) for x in actual_solve])))).decode()) # adjust the solution for rand() calls

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- reverse_engineering

## Tools

pwntools, pycryptodome

## Phases

### analysis: Review the documented script

## SETUP ### ## LOOP ### ### SOLVE SUDOKU ### # solve the right way #print(actual_solve) #print(b64encode(long_to_bytes(int(''.join([''.join(list(map(str,x))) for x in actual_solve])))).decode()) # adjust the solution for rand() calls

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
from Crypto.Util.number import bytes_to_long, long_to_bytes
from base64 import b64decode, b64encode
import sudokum
from ctypes import CDLL
from time import time as t
from pwn import *

### SETUP ###
p = remote('magnum-opus.chals.sekai.team', 1337, ssl=True)
libc = CDLL('/lib/x86_64-linux-gnu/libc.so.6')

### LOOP ###
for _ in range(10):
    ### SOLVE SUDOKU ###
    inp = p.recvline().decode().strip()
    print(f'Puzzle {_}: {inp}')
    libc.srand(int(t()))

    # solve the right way
    inp = str(bytes_to_long(b64decode(inp))).zfill(81)
    grid = [[int(inp[i+j]) for j in range(9)] for i in range(0, 81, 9)]
    actual_solve = sudokum.solve(grid)[1]

    #print(actual_solve)
    #print(b64encode(long_to_bytes(int(''.join([''.join(list(map(str,x))) for x in actual_solve])))).decode())

    # adjust the solution for rand() calls
    for b in range(11):
        row = libc.rand() % 9
        col = libc.rand() % 9
        num = libc.rand() % 9 + 1
        actual_solve[row][col] = num

    answer = b64encode(long_to_bytes(int(''.join([''.join(list(map(str,x))) for x in actual_solve]))))
    print(f'Answer {_}: {answer}')
    p.sendline(answer)

### FLAG ###    
p.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `reverse/magnum-opus/solution/solve.py`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/magnum-opus/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
