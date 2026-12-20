# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D15204AB69DAA1DC`
> Repository: 0xL4ugh/0xL4ugh-CTF-V5-public
> Original path: misc/SpareChange/Solver/solver.py
> Source: https://github.com/0xL4ugh/0xL4ugh-CTF-V5-public/blob/4d960bc7355ed178b1949bdfffcc9cbd8f65ea55/misc/SpareChange/Solver/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 XL 4 Ugh CTF V 5 Public
**Difficulty:** 

## Description

!/usr/bin/env python3 p = remote("{target_ip}", 1337)

## Concept

!/usr/bin/env python3 p = remote("{target_ip}", 1337)

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 p = remote("{target_ip}", 1337)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
#!/usr/bin/env python3
from pwn import *

context.log_level = 'info'
p = process(["python3", "main.py"])
#p = remote("{target_ip}", 1337)

def buy(amount):
    p.sendlineafter(b"> ", b"1")
    p.sendlineafter(b"amount > ", str(amount).encode())

def sell(amount):
    p.sendlineafter(b"> ", b"2")
    p.sendlineafter(b"amount > ", str(amount).encode())

def future():
    p.sendlineafter(b"> ", b"3")

def flag():
    p.sendlineafter(b"> ", b"4")
    print(p.recvall(timeout=2).decode())

for i in range(100):
    buy(0.1)
    buy(0.2)
    sell(0.3)

p.interactive()
future()
flag()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `0xL4ugh/0xL4ugh-CTF-V5-public`
- Path: `misc/SpareChange/Solver/solver.py`
- Commit: `4d960bc7355ed178b1949bdfffcc9cbd8f65ea55`
- URL: https://github.com/0xL4ugh/0xL4ugh-CTF-V5-public/blob/4d960bc7355ed178b1949bdfffcc9cbd8f65ea55/misc/SpareChange/Solver/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
