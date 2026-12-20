# Tripolar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2138DF33C26CB23`
> Repository: rishitsaiya/ASIS-CTF-Writeups
> Original path: Crypto/Tripolar/README.md
> Source: https://github.com/rishitsaiya/ASIS-CTF-Writeups/blob/ebcacac8eeb10e20fc3172c88febe6f14ebae42e/Crypto/Tripolar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The main idea finding the flag is reversing the function approach to obtain numbers in function.

## Concept

The main idea finding the flag is reversing the function approach to obtain numbers in function.

## Objective

Reproduce the documented solution for Tripolar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step-3:
- Step-5:

## Tools

file, pycryptodome

## Phases

### analysis: Step-3:

The only approach here is to find a way to get back (x, y, z) from crow. Although this function looks complicated, it can be simplified to a much nicer version. Let a = x + y + z + 1, b = x + y + 1. With our knowledge learned in highschool, crow can be simplified as:

Documented artifact:
crow = (a**3 + 3*(b**2) + 2*b - 6*y - z - 6) // 6

### analysis: Step-5:

The following Crack.py helps us to find the flag.

```py
from Crypto.Util.number import *

def crow(x, y, z):
    print('x', x)
    print('y', y)
    print('z', z)
    return (x**3 + 3*(x + 2)*y**2 + y**3 + 3*(x + y + 1)*z**2 + z**3 + 6*x**2 + (3*x**2 + 12*x + 5)*y + (3*x**2 + 6*(x + 1)*y + 3*y**2 + 6*x + 2)*z + 11*x) // 6

def root(n, k):
      low = 0
      high = n + 1
      while high > low + 1:
         mid = (low + high) >> 1
         mr = mid**k
         if mr == n:
            return (mid, 1)
         if mr  n:
            high = mid
      return (low, 0)

def rev_crow(cr, delta = 0):
        cr *= 6
        a = root(cr, 3)[0]
        print('a', a)
        cr = cr - a**3
        b = root(cr // 3, 2)[0] + delta
        print('b', b)
        cr = 3*b*b + 2*b - cr
        r = a - b
        cr = cr - r - 6
        q = cr // 6
        p = b - q - 1
        print('p', p)
        print('q', q)
        print('r', r)
        print('crow', crow(p, q, r))
        return p, q, r

cr = open('flag.enc', "rb").read()
cr = bytes_to_long(cr)
print('crow', cr)
pq, qr, rp = rev_crow(cr)
pqr = root(pq*qr*rp, 2)[0]
_enc = pqr // qr
_hash = pqr // pq
pk = pqr // rp
print('enc', _enc)
print('hash', _hash)
print('pk', pk)
p, q, r = rev_crow(pk, 1)
e, n = 31337, p * q * r
phi = (p - 1)*(q - 1) * (r - 1)
d = inverse(e, phi)
pt = pow(_enc, d, n)
print(long_to_bytes(pt))
```

## Source

- Repository: `rishitsaiya/ASIS-CTF-Writeups`
- Path: `Crypto/Tripolar/README.md`
- Commit: `ebcacac8eeb10e20fc3172c88febe6f14ebae42e`
- URL: https://github.com/rishitsaiya/ASIS-CTF-Writeups/blob/ebcacac8eeb10e20fc3172c88febe6f14ebae42e/Crypto/Tripolar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
