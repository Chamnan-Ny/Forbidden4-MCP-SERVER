# Serifin (Crypto, 140p, 33 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E21C5AF3CD307BCC`
> Repository: p4-team/ctf
> Original path: 2019-11-16-asis-finals/serifin/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/serifin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 11 16 Asis Finals
**Difficulty:** 

## Description

Public 2019 11 16 asis finals write-up for Serifin (Crypto, 140p, 33 solved).

## Concept

Public 2019 11 16 asis finals write-up for Serifin (Crypto, 140p, 33 solved).

## Objective

Reproduce the documented solution for Serifin (Crypto, 140p, 33 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def genPrime(nbit):
    while True:
        p = getPrime(512)
        if p % 9 == 1 and p % 27 >= 2:
            q = gmpy2.next_prime(serifin(p, 3) + serifin(p, 9) + serifin(p, 27))
            if q % 9 == 1 and q % 27 >= 2:
                return int(p), int(q)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def find_factors(N):
    F. = PolynomialRing(Zmod(N), implementation='NTL')   
    i = 0
    while True:
        poly = x*(2**350)+i
        poly = poly.monic()
        roots = poly.small_roots(beta=0.5)
        if roots:
            for root in roots:
                if root != 0:
                    q = int(root)*(2**350)+i
                    p = int(N)/int(q)
                    return p,q
        i=i+1
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def cubic_root_prime(c,p):
    F. = PolynomialRing(Zmod(p), implementation='NTL')
    poly = x^3 - c
    return [root for (root,_) in poly.roots()]
        
def cubic_composite_root(c, p, q):
    rootsp, rootsq = cubic_root_prime(c,p), cubic_root_prime(c, q)
    return [CRT([int(rp), int(rq)],[p,q]) for rp, rq in itertools.product(rootsp, rootsq)]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
c = 78643169701772559588799235367819734778096402374604527417084323620408059019575192358078539818358733737255857476385895538384775148891045101302925145675409962992412316886938945993724412615232830803246511441681246452297825709122570818987869680882524715843237380910432586361889181947636507663665579725822511143923
    for solution in cubic_composite_root(c,p,q):
        flag = long_to_bytes(solution)
        if "ASIS" in flag:
            print(flag)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-16-asis-finals/serifin/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/serifin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
