# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90D8F3F014D114EC`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: crypto/lost modulus/solve/solve.py
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/crypto/lost%20modulus/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

# add 7 to give some padding, this number can be tweaked # p = remote('localhost', 1337) # nc fun.chall.seetf.sg 30004

## Concept

# add 7 to give some padding, this number can be tweaked # p = remote('localhost', 1337) # nc fun.chall.seetf.sg 30004

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto

## Tools

netcat, pwntools, gmpy2

## Phases

### analysis: Review the documented script

# add 7 to give some padding, this number can be tweaked # p = remote('localhost', 1337) # nc fun.chall.seetf.sg 30004

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from libnum import n2s, s2n
from pwn import *
from math import gcd
import gmpy2

def generateRelatedMessages():
    start = s2n(b"SEE{xxx") # add some x to give more padding for the cubic root
    curr_bitlength = start.bit_length()

    # add 7 to give some padding, this number can be tweaked
    start  1600
    assert n2s(large_msg).startswith(b'SEE{')
    assert 500 < small_msg.bit_length() <=600

    return large_msg, small_msg

m1,m2 = generateRelatedMessages()

def collectMultiplesOfModulus():
    # p = remote('localhost', 1337)
    p = remote('fun.chall.seetf.sg', 30004)
    # nc fun.chall.seetf.sg 30004
    p.recvuntil(b'(as integer) :')
    p.sendline(str(m1).encode('utf-8'))
    p.recvuntil(b'(as integer) :')
    p.sendline(str(m2).encode('utf-8'))
    p.recvuntil(b'Ciphers: \n')

    line = p.recvline()
    c1,c2 = eval(line)

    num1 = c2**3 - c1
    p.close()
    return num1

#collect 4 multiples of modulus to be safe, if you're lucky 2 is sufficient
modulus_multiples = [collectMultiplesOfModulus() for _ in range(4)]

modulus = gcd(*modulus_multiples)
print("Modulus found:", modulus)

#Square root the modulus multiple times until flag is valid
gmpy2.get_context().precision=3000 #this line is necessary to make sure no bytes are lost
while True:
    flag = int(gmpy2.root(modulus,2))
    try:
        print("Flag:", n2s(flag).decode('utf-8'))
        break
    except:
        modulus = flag
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `crypto/lost modulus/solve/solve.py`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/crypto/lost%20modulus/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
