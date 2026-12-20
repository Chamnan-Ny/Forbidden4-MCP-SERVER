# PlaidCTF CTF 2015: Curious

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-589A7409063C8425`
> Repository: ctfs/write-ups-2015
> Original path: plaidctf-2015/crypto/curious/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/crypto/curious/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** PlaidCTF 2015
**Difficulty:** 

## Description

by xarsman _This write-up is made by Xarsman of the HacknamStyle CTF team._ We are given a file which contained a list of tuples {N : e : c}. This seems like a common RSA encryption and we get the public key {N,e} = {modulus, exponent} and {c} = {ciphertext}. If you aren't familiar with the RSA cryptosystem I suggest you read up on wikipedia first before continuing this write-up. The first thing we might notice is that the public exponent e is quite large. Usually this is 65537 == 2*16 + 1 or in some case even 3. Our exponent though is of the same size as N which is unusual. After some googling and digging around we figure that this large public exponent means that there is a large chance th

## Concept

by xarsman _This write-up is made by Xarsman of the HacknamStyle CTF team._ We are given a file which contained a list of tuples {N : e : c}. This seems like a common RSA encryption and we get the public key {N,e} = {modulus, exponent} and {c} = {ciphertext}. If you aren't familiar with the RSA cryptosystem I suggest you read up on wikipedia first before continuing this write-up. The first thing we might notice is that the public exponent e is quite large. Usually this is 65537 == 2*16 + 1 or in some case even 3. Our exponent though is of the same size as N which is unusual. After some googling and digging around we figure that this large public exponent means that there is a large chance th

## Objective

Reproduce the documented solution for PlaidCTF CTF 2015: Curious and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

by xarsman _This write-up is made by Xarsman of the HacknamStyle CTF team._ We are given a file which contained a list of tuples {N : e : c}. This seems like a common RSA encryption and we get the public key {N,e} = {modulus, exponent} and {c} = {ciphertext}. If you aren't familiar with the RSA cryptosystem I suggest you read up on wikipedia first before continuing this write-up. The first thing we might notice is that the public exponent e is quite large. Usually this is 65537 == 2*16 + 1 or in

```python
def wiener_attack(N,e):
    (p,q,d) = (0,0,0)
    conv=convergents(partial_quotiens(e,N))
    for frac in conv:
        (k,d)=frac
        if k == 0:
            continue
        y = -(N - phiN(e, d, k) + 1)
        discr = y*y - 4*N
        if(discr>=0):
            # we need a perfect squared discriminant
            sqr_discr = is_perfect_square(discr)
            # test if discr is positive and the roots are integers
            if sqr_discr!=-1 and (-y+sqr_discr)%2==0:
                p = ((-y+sqr_discr)/2)
                q = ((-y-sqr_discr)/2)
                return p, q, d
    return p, q, d
```

### analysis: Write-up (command 2)

by xarsman _This write-up is made by Xarsman of the HacknamStyle CTF team._ We are given a file which contained a list of tuples {N : e : c}. This seems like a common RSA encryption and we get the public key {N,e} = {modulus, exponent} and {c} = {ciphertext}. If you aren't familiar with the RSA cryptosystem I suggest you read up on wikipedia first before continuing this write-up. The first thing we might notice is that the public exponent e is quite large. Usually this is 65537 == 2*16 + 1 or in

```python
from wiener_attack import *

nlist = list()
elist = list()
clist = list()
with open('captured_a4ff19205b4a6b0a221111296439b9c7') as f:
    # read the line {N : e : c} and do nothing with it
    f.readline()
    for i in f.readlines():
        (N, e, c) = i[1:-2].split(" : ")
        N = long(N, 16)
        e = long(e, 16)
        c = long(c, 16)
        nlist.append(N)
        elist.append(e)
        clist.append(c)

solutions = []
for i in range(0, len(elist)):
    (p,q,d) = wiener_attack(nlist[i],elist[i])
    if p != 0 and q != 0:
        solutions.append((nlist[i],clist[i],d))
    print "i: ", i
    print "p: ", p
    print "q: ", q
    print

for j in range(len(solutions)):
    (n,c,d) = solutions[j]
    plain = pow(c, d, n)
    print hex(plain)
    print hex(plain)[2:-1].decode('hex')
```

### analysis: Write-up (command 3)

by xarsman _This write-up is made by Xarsman of the HacknamStyle CTF team._ We are given a file which contained a list of tuples {N : e : c}. This seems like a common RSA encryption and we get the public key {N,e} = {modulus, exponent} and {c} = {ciphertext}. If you aren't familiar with the RSA cryptosystem I suggest you read up on wikipedia first before continuing this write-up. The first thing we might notice is that the public exponent e is quite large. Usually this is 65537 == 2*16 + 1 or in

```bash
python curious_solve.py
..
flag_S0Y0UKN0WW13N3R$4TT4CK!
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `plaidctf-2015/crypto/curious/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/crypto/curious/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
