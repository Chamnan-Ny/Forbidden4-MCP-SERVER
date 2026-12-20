# Gaston La Paffe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37CFD0688B27F27B`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Crypto/Gaston.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Gaston.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

The signature scheme is using polynomials in (Q is a prime) represented as arrays. Given a private key: the public key is defined as: The addition for polynomials is the standard addition, but the multiplication is a little bit different: the coefficient corresponding to degree k is the soustraction of the k-th usual coefficient for the multiplication with the (k+N)-th coefficient. Signing a message m is performed as follows: two polynomials y_1, y_2 are randomly sampled; h = a*y_1 + y_2; c = SHA512(h || m); (z1, z2) = (s1*c+y1, s2*c+y2) the signature is (y1, z1, z2, c). The scheme is sound, as given a message m, a signature and the public key, we can verify the signature as follows: (temp1,

## Concept

Reproduce the documented solution for Gaston La Paffe and recover the flag.

## Objective

Reproduce the documented solution for Gaston La Paffe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Analysis
- Analysis (command 2)
- Solution

## Tools

python, pycryptodome

## Phases

### analysis: Analysis

The signature scheme is using polynomials in (Q is a prime) represented as arrays. Given a private key: the public key is defined as: The addition for polynomials is the standard addition, but the multiplication is a little bit different: the coefficient corresponding to degree k is the soustraction of the k-th usual coefficient for the multiplication with the (k+N)-th coefficient. Signing a message m is performed as follows: two polynomials y_1, y_2 are randomly sampled; h = a*y_1 + y_2; c = SH

Documented artifact:
h' = temp1 - temp2
h' = a*z1 + z2 - t*c
h' = a*(s1*c + y1) + s2*c + y2 - (a*s1 + s2)*c
h' = a*y1  + y2

### analysis: Analysis (command 2)

The signature scheme is using polynomials in (Q is a prime) represented as arrays. Given a private key: the public key is defined as: The addition for polynomials is the standard addition, but the multiplication is a little bit different: the coefficient corresponding to degree k is the soustraction of the k-th usual coefficient for the multiplication with the (k+N)-th coefficient. Signing a message m is performed as follows: two polynomials y_1, y_2 are randomly sampled; h = a*y_1 + y_2; c = SH

Documented artifact:
z1 = s1*c+y1

### exploitation: Solution

The difficult part is to retrieve s1 from the relation z1 = s1*c+y1. Let's expand the computation from s1*c: We get the second line by performing a change of variable k <- k-N and by removing zero terms from the inner sum. This is a system of N equations (one for every k) with N unknown variables (the s_i). We also know that the c_i are 0 or 1, so there is no modulo happening except for negative numbers, so we can just state that every value greater that Q/2 is negative. So we can just inverse t

```python
import json
from Crypto.Util.Padding import unpad

from gaston import *

serv = Server(Q, B, N)

with open('output.txt', 'r') as f:
    s = f.read().split("\n")
    pk = json.loads(s[0])
    signatures = json.loads(s[1])
    ctxt = json.loads(s[2])

a = pk["a"]
t = pk["t"]
z1 = signatures[0]["z1"]
z2 = signatures[0]["z2"]
y1 = signatures[0]["y1"]
c = signatures[0]["c"]

z1_y1 = [x if x < Q//2 else x-Q for x in serv.poly_sub(z1, y1)]

A = [[c[k-i] for i in range(k+1)] + [-c[k+N-i] for i in range(k+1,N)] for k in range(N)]
A = np.matrix(A)
s1 = A.getI().dot(z1_y1)
s1 = [int(np.round(s1[0,i], 0)) % Q for i in range(N)]

s2 = serv.poly_sub(t, serv.poly_mul(a, s1))

key = SHA256.new(str(s1).encode() + str(s2).encode()).digest()
E = AES.new(key, AES.MODE_CBC, iv = bytes.fromhex(ctxt["iv"]))
ptxt = unpad(E.decrypt(bytes.fromhex(ctxt["enc"])), 16)
print(ptxt)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Crypto/Gaston.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Gaston.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
