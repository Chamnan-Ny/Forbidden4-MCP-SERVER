# Easyrsa Solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F574FADC21E99DA`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/RickAstley/T10_EasyRSA/EasyRSA_Solve.ipynb
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T10_EasyRSA/EasyRSA_Solve.ipynb
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Easyrsa Solve.

## Concept

Reproduce the documented solution for Easyrsa Solve and recover the flag.

## Objective

Reproduce the documented solution for Easyrsa Solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from Crypto.Util.number import *
import sympy, gmpy2
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def p_prime(p):
    while 1:
        p=p-2
        if(sympy.isprime(p)):
            return p
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
Qv = [0 for i in range(10)]
Qv[-1] = 80096058210213458444437404275177554701604739094679033012396452382975889905967
valueQ = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819
for i in range(9,0,-1):
    Qv[i-1] = p_prime(Qv[i])
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
base = 65537
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
n = 1
for i in range(10):
    n *= Qv[i]
phi_1 = 1
for i in range(10):
    phi_1*=(Qv[i]-1)
d=gmpy2.invert(base,phi_1)
_Q_1=pow(valueQ,d,n)
_Q=sympy.nextprime(_Q_1)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def getPrime(A, B):
    k = 1
    for i in range(B+1, A):
        k = (k*i)%A
    res = (-gmpy2.invert(k,A))%A
    return sympy.nextprime(res)
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/RickAstley/T10_EasyRSA/EasyRSA_Solve.ipynb`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T10_EasyRSA/EasyRSA_Solve.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
