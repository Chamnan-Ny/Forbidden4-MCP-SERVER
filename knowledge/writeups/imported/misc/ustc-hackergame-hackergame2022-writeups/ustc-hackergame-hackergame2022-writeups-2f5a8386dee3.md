# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FEF3BF6866BD4F1`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/置换魔群/python-exp/solver.py
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/置换魔群/python-exp/solver.py
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

modified from [A000793](http://oeis.org/A000793) compute terms a(0)..a(2*N) with items < N

## Concept

modified from [A000793](http://oeis.org/A000793) compute terms a(0)..a(2*N) with items < N

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Tools

pwntools, pycryptodome, sympy

## Phases

### analysis: Review the documented script

modified from [A000793](http://oeis.org/A000793) compute terms a(0)..a(2*N) with items < N

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import operator
from Crypto.Util.number import *
from sympy import primerange, factorint,prod
from tqdm import tqdm
from pwn import *
import pickle
from math import lcm
import re
from permutation_group import permutation_element,permutation_group
from random import sample
from sympy.ntheory.modular import crt

s2n = lambda x: [int(x) for x in re.findall(r"\-?\d+\.?\d*",x)]
factor = lambda x: list(factorint(x).items())

# modified from [A000793](http://oeis.org/A000793)
# compute terms a(0)..a(2*N) with items  your choice: ", b"1")
    for _ in range(15):
        io.recvuntil(b"[+] RSA public key: ")
        n,e = s2n(io.recvline().decode().strip())
        G = permutation_group(n)
        io.recvline()
        enc = G(s2n(io.recvline().decode().strip()))
        phi = enc.order()
        s = enc**(inverse(e,phi))
        io.sendlineafter(b"> your answer: ",str(s.permutation_list).encode())
        print(io.recvline())
    print(io.recvline())
    
# solve1()   

def solve2():
    io.sendlineafter(b"> your choice: ", b"2")
    for _ in range(15):
        io.recvuntil(b"DH public key: ")
        PubKey = s2n(io.recvline().decode().strip())
        n,g = PubKey[0],PubKey[1:]
        G = permutation_group(n)
        g = G(g)
        Y = G(s2n(io.recvline().decode().strip()))
        secret = <REDACTED_SECRET> 
        print(f"[+] crack secrete: {secret}")
        io.sendlineafter(b"> your answer: ",str(secret).encode())
        print(io.recvline())
    print(io.recvline())
    
def random_perm(n,order):
    factors = factor(order)
    tuple_len = [p**e for p,e in factors]
    remained = list(range(1,n+1))
    result = [0]*n
    for tl in tuple_len:
        sub = sample(remained,tl)
        for i in range(tl):
            result[sub[i]-1]=sub[(i+1)%tl]
        remained = [x for x in remained if x not in sub]
        
    while result.count(0)!=0:
        sub = sample(list(remained),1)
        result[sub[0]-1]=sub[0]
        remained = [x for x in remained if x not in sub]
    L = sorted(result)
    for i in range(1,n+1):
        assert int(i) == int(L[i-1]),f"{i}"
    return result
        
    
def solve3():
    io.sendlineafter(b"> your choice: ", b"3")
    for _ in range(15):
        io.recvuntil(b"DH public key: ")
        n = s2n(io.recvline().decode().strip())[0]
        G = permutation_group(n)
        secret_bound = s2n(io.recvline().decode().strip())[0]
        # order1,order2 = max_order_element_combine(n,2)
        order1,order2 = Landu_expand(n)
        print(f"[+] crack with probability {int(lcm(order1,order2))/int(secret_bound)}")
        # g1 = random_perm(n,order1)
        # g2 = random_perm(n,order2)
        g1 = G.random_order_element(order1)
        g2 = G.random_order_element(order2)
        io.sendlineafter(b"(a list): ",str(g1).encode())  
        Y1 = s2n(io.recvline().decode().strip())[1:]
        io.sendlineafter(b"(a list): ",str(g2).encode())
        Y2 = s2n(io.recvline().decode().strip())[1:]
        Y1,g1,Y2,g2 = G(Y1),G(g1),G(Y2),G(g2)
        dlp1 = Y1.log(g1)
        dlp2 = Y2.log(g2)
        assert g1**dlp1 == Y1
        assert g2**dlp2 == Y2
        recovered_secrert = crt([order1,order2],[dlp1,dlp2])[0]
        io.sendlineafter(b"> your answer: ",str(recovered_secrert).encode())
        print(io.recvline())
    print(io.recvline())

solve1()
solve2()
solve3()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/置换魔群/python-exp/solver.py`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/置换魔群/python-exp/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
