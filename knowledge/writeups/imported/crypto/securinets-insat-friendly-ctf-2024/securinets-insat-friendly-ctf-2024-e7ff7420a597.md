# RSA 3 solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E3BAE98DD85D785`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Crypto/RSA_3/RSA_3_solver.py
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Crypto/RSA_3/RSA_3_solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Given values Step 1: Use the Extended Euclidean Algorithm to find coefficients s1 and s2

## Concept

Given values Step 1: Use the Extended Euclidean Algorithm to find coefficients s1 and s2

## Objective

Use the documented RSA 3 solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- RSA 3 solver
- crypto

## Tools

gmpy2, pycryptodome

## Phases

### analysis: Review the documented script

Given values Step 1: Use the Extended Euclidean Algorithm to find coefficients s1 and s2

**Expected:** The script's inputs and assumptions match the target.

### exploitation: RSA 3 solver

Run the documented RSA 3 solver script with challenge-specific values.

```python
from Crypto.Util.number import long_to_bytes, inverse
from gmpy2 import iroot

# Given values
n = 8298232832557779165642568688802433012489581247231191888479510911015306473265728786076358309051720683403847251927146410008022750148812822375234802808658397
e1 = 5
ciphertext1 = 7611556122577415112210529426872991308187196876396054246914338018377600487553046800777125501339576995163885571672393185787648756786539304271560901275280928
e2 = 17
ciphertext2 = 4426515305111583405180029048732181557535316286857631111340077481869273384649493412824424568570078126498459735464049970809300130889395721864827529236783207

# Step 1: Use the Extended Euclidean Algorithm to find coefficients s1 and s2
def extended_euclidean_algorithm(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_euclidean_algorithm(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def negative_pow(a, b, n):
    res = int(inverse(a, n))
    res = pow(res, b*(-1), n)
    return res

gcd_val, s1, s2 = extended_euclidean_algorithm(e1, e2)

if s1 < 0:
    c1 = negative_pow(ciphertext1, s1, n)
else:
    c1 = pow(ciphertext1, s1, n)
if s2 < 0:
    c2 = negative_pow(ciphertext2, s2, n)
else:
    c2 = pow(ciphertext2, s2, n)
ct = c1*c2 % n
m = int(iroot(ct, gcd_val)[0])
print(long_to_bytes(m).decode('utf-8'))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Crypto/RSA_3/RSA_3_solver.py`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Crypto/RSA_3/RSA_3_solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
