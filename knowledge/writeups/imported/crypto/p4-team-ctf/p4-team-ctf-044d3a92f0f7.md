# dsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AF140704E293B95`
> Repository: p4-team/ctf
> Original path: 2016-09-09-asis-final/dsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/dsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 09 09 Asis Final
**Difficulty:** 

## Description

ENG PL We are given following python code - it is supposed to sign messages: This challenge asks us to recover private key (x) given only a handful (around 40) signatures, public key, and public parameters given (attached to this solution in github). After a while, we find a vulnerability in this challenge - This is obviously insecure, as only 1024 ks can possibly be generated. If only we could recover k, this challenge would be trivial - given k we can calculate privkey from linear equation: But we don't know k... yet. After another while, we noticed that if we could find two messages encrypted with the same k, challenge would be easy again. We could solve system of linear equations: ...whe

## Concept

ENG PL We are given following python code - it is supposed to sign messages: This challenge asks us to recover private key (x) given only a handful (around 40) signatures, public key, and public parameters given (attached to this solution in github). After a while, we find a vulnerability in this challenge - This is obviously insecure, as only 1024 ks can possibly be generated. If only we could recover k, this challenge would be trivial - given k we can calculate privkey from linear equation: But we don't know k... yet. After another while, we noticed that if we could find two messages encrypted with the same k, challenge would be easy again. We could solve system of linear equations: ...whe

## Objective

Reproduce the documented solution for dsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dsa (Crypto, 333p)
- Dsa (Crypto, 333p) (command 2)
- Dsa (Crypto, 333p) (command 3)

## Tools

python, radare2, pycryptodome

## Phases

### analysis: Dsa (Crypto, 333p)

ENG PL We are given following python code - it is supposed to sign messages: This challenge asks us to recover private key (x) given only a handful (around 40) signatures, public key, and public parameters given (attached to this solution in github). After a while, we find a vulnerability in this challenge - This is obviously insecure, as only 1024 ks can possibly be generated. If only we could recover k, this challenge would be trivial - given k we can calculate privkey from linear equation: Bu

```python
#!/usr/bin/python

from hashlib import *
from Crypto.Util.number import *
from gmpy import *
import os

def param_gen():
    q = getPrime(1024)
    while True:
        t = 2*getRandomRange(1, 2**256)
        p = t*q + 1
        if is_prime(p):
            break
    while True:
        h = getRandomRange(1, p-1)
        g = pow(h, (p-1)/q, p)
        if g != 1:
            break
    return (p, q, g)

def key_gen(params):
    p, q, g = params
    x = getRandomRange(1, q)
    y = pow(g, x, p)
    pubkey, privkey = y, x
    return pubkey, privkey

def sign(msg, privkey, params):
    p, q, g = params
    while True:
        k = getRandomRange(1, 1024) * pow(pubkey, privkey, p) % q
        r = pow(g, k, p) % q
        s = invert(k, q) * ( int(sha512(msg).hexdigest(), 16) + privkey * r) % q
        if r*s != 0 :
            break
    return (int(r), int(s))

def verify(msg, signature, pubkey, params):
    p, q, g = params
    r, s = signature
    if (0 < r < q) and  (0 < s < q) :
        w = invert(s, q)
        u1 = (int(sha512(msg).hexdigest(), 16) * w) % q
        u2 = (r * w) % q
        v = ((pow(g, u1, p) * pow(pubkey, u2, p)) % p) % q
        if v == r:
            return True
    return False

params = param_gen()
p, q, g = params
print params
pubkey, privkey = key_gen(params)

for i in range(0, 40):
    msg = '<REDACTED_FLAG>'
    signature = sign(msg, privkey, params)
    r, s = signature
    print str((msg, r, s))
```

### analysis: Dsa (Crypto, 333p) (command 2)

ENG PL We are given following python code - it is supposed to sign messages: This challenge asks us to recover private key (x) given only a handful (around 40) signatures, public key, and public parameters given (attached to this solution in github). After a while, we find a vulnerability in this challenge - This is obviously insecure, as only 1024 ks can possibly be generated. If only we could recover k, this challenge would be trivial - given k we can calculate privkey from linear equation: Bu

```python
k = getRandomRange(1, 1024) * pow(pubkey, privkey, p) % q
```

### analysis: Dsa (Crypto, 333p) (command 3)

ENG PL We are given following python code - it is supposed to sign messages: This challenge asks us to recover private key (x) given only a handful (around 40) signatures, public key, and public parameters given (attached to this solution in github). After a while, we find a vulnerability in this challenge - This is obviously insecure, as only 1024 ks can possibly be generated. If only we could recover k, this challenge would be trivial - given k we can calculate privkey from linear equation: Bu

```python
s = invert(k, q) * ( int(sha512(msg).hexdigest(), 16) + privkey * r) % q

s * k - int(sha512(msg).hexdigest(), 16) * invert(r, q) % q = privkey
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-09-09-asis-final/dsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-09-09-asis-final/dsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
