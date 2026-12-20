# concrete trap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCCC03A8826AFFDB`
> Repository: Adamkadaban/CTFs
> Original path: 1.CTFs/CSAW Red 2020/rev/concrete_trap/exploit.py
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/CSAW%20Red%202020/rev/concrete_trap/exploit.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 1.CTFs
**Difficulty:** 

## Description

!/bin/python3 from pwn import * stage 1 stage 2

## Concept

!/bin/python3 from pwn import * stage 1 stage 2

## Objective

Use the documented concrete trap script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- concrete trap
- reverse_engineering
- Python

## Tools

python, pwntools, z3

## Phases

### analysis: Review the documented script

!/bin/python3 from pwn import * stage 1 stage 2

**Expected:** The script's inputs and assumptions match the target.

### exploitation: concrete trap

Run the documented concrete trap script with challenge-specific values.

```python
#!/bin/python3

# from pwn import *
from z3 import *

'''
p = process('./concrete_trap')

# stage 1

p.sendline('u_will_never_guess_this_because_its_so_long')
'''
# stage 2

local_20 = Int('local_20')
local_1c = Int('local_1c')

s = Solver()

local_18 = Int('local_18')

local_18 = local_20

local_14 = Int('local_14')

zero = Int('zero')
s.add(zero == 0)

while(local_14 > zero):
	local_18 = local_18 ^ local_1c + local_20 * local_14
	local_14 = local_14 - 1

s.add(local_18 == 0x7169)

if s.check():
	m = s.model()
	print(m)
else:
	print('No solutions found')
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `1.CTFs/CSAW Red 2020/rev/concrete_trap/exploit.py`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/1.CTFs/CSAW%20Red%202020/rev/concrete_trap/exploit.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
