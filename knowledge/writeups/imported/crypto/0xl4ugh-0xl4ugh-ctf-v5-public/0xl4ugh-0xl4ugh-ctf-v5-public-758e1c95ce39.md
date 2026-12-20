# Solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D6EBEF9C2FA6309`
> Repository: 0xL4ugh/0xL4ugh-CTF-V5-public
> Original path: crypto/Bitcoin/Solver/solve.py
> Source: https://github.com/0xL4ugh/0xL4ugh-CTF-V5-public/blob/4d960bc7355ed178b1949bdfffcc9cbd8f65ea55/crypto/Bitcoin/Solver/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 0 XL 4 Ugh CTF V 5 Public
**Difficulty:** 

## Description

!/usr/bin/env python3 # r = remote("localhost", 1337)

## Concept

!/usr/bin/env python3 # r = remote("localhost", 1337)

## Objective

Use the documented Solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- Solver
- crypto
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # r = remote("localhost", 1337)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: Solver

Run the documented Solver script with challenge-specific values.

```python
#!/usr/bin/env python3
from pwn import *
import re
import sys
from math import gcd

def get_point():
    # r = remote("localhost", 1337)
    r = process(["python3", "chall.py"])
    
    r.recvuntil(b"Phase 1:")
    for i in range(5):
        r.recvuntil(f"Query [{i+1}/5]".encode())
        r.sendline(b"Point(infinity)") 
        r.sendline(b"Point(infinity)")

    r.recvuntil(b"Phase 2:")
    
    r.recvuntil(b"Round [1/5]")
    r.recvuntil(b"Given C1: Point(")
    c1_txt = r.recvuntil(b")", drop=True).decode()
    r.recvuntil(b"Given C2: Point(")
    c2_txt = r.recvuntil(b")", drop=True).decode()
    
    x1, y1 = map(int, c1_txt.split(','))
    x2, y2 = map(int, c2_txt.split(','))
    
    r.close()
    return [(x1, y1), (x2, y2)]

def get_points():
    all_points = []
    
    while len(all_points)  ", f"Point({P_sing_x}, {P_sing_y})".encode())
    r.sendlineafter(b"Input C2 > ", b"Point(infinity)")
    
    out = r.recvline()
    if b"Output S" not in out: out = r.recvline()
    
    if b"infinity" in out:
        log.error("Oracle returned infinity.")
        return

    m = re.search(rb"Point\(\s*(\d+)\s*,\s*(\d+)\s*\)", out)
    Sx, Sy = int(m.group(1)), int(m.group(2))
    
    # phi(P) = x/y
    phi_P = (P_sing_x * pow(P_sing_y, -1, p)) % p
    phi_S = (Sx * pow(Sy, -1, p)) % p
    
    # S = -d * P  =>  phi(S) = -d * phi(P)
    # d = -phi(S) / phi(P)
    d = (-phi_S * pow(phi_P, -1, p)) % p
    log.success(f"Recovered Secret d: {d}")
    
    for i in range(4):
        r.recvuntil(f"Query [{i+2}/5]".encode())
        r.sendline(b"Point(infinity)")
        r.sendline(b"Point(infinity)")

    r.recvuntil(b"Phase 2:")

    def add(P, Q):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0] and P[1] == -Q[1] % p: return None
        if P == Q:
            m = (3 * P[0]**2 + a) * pow(2 * P[1], -1, p)
        else:
            m = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p)
        rx = (m**2 - P[0] - Q[0]) % p
        ry = (m * (P[0] - rx) - P[1]) % p
        return (rx, ry)

    def mul(n, P):
        R = None
        while n > 0:
            if n % 2 == 1: R = add(R, P)
            P = add(P, P)
            n //= 2
        return R
    
    def neg(P):
        return (P[0], -P[1] % p)

    for i in range(5):
        r.recvuntil(b"Given C1: Point(")
        c1_txt = r.recvuntil(b")", drop=True).decode()
        r.recvuntil(b"Given C2: Point(")
        c2_txt = r.recvuntil(b")", drop=True).decode()
        
        C1 = tuple(map(int, c1_txt.split(',')))
        C2 = tuple(map(int, c2_txt.split(',')))
        
        # P = C2 - d*C1
        term = mul(d, C1)
        P_plain = add(C2, neg(term))
        
        log.info(f"Solved Round {i+1}")
        r.sendlineafter(b"Recovered Point P > ", f"Point({P_plain[0]}, {P_plain[1]})".encode()) 
    r.interactive()
        

if __name__ == "__main__":
    pts = get_points()
    if len(pts) >= 4:
        p, a, b = recover_parameters(pts)
        if p:
            pwn(p, a, b)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `0xL4ugh/0xL4ugh-CTF-V5-public`
- Path: `crypto/Bitcoin/Solver/solve.py`
- Commit: `4d960bc7355ed178b1949bdfffcc9cbd8f65ea55`
- URL: https://github.com/0xL4ugh/0xL4ugh-CTF-V5-public/blob/4d960bc7355ed178b1949bdfffcc9cbd8f65ea55/crypto/Bitcoin/Solver/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
