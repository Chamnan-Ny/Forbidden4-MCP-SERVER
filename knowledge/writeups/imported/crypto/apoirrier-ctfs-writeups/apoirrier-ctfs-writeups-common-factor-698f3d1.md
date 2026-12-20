# Common Factor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8ACF5333C4931490`
> Repository: apoirrier/CTFs-writeups
> Original path: TMUCTF2021/Crypto/CommonFactor.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Crypto/CommonFactor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TMUCTF 2021
**Difficulty:** 

## Description

We are given a Python file and its output as a text file (you can find it here if interested). The goal will be to decrypt the message.

## Concept

Reproduce the documented solution for Common Factor and recover the flag.

## Objective

Reproduce the documented solution for Common Factor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution

I give the modulus to factordb, and I get only 3 out of the five primes it is composed of. Well I think my ciphertext and plaintext are smaller than N' = p1*p2*p3, so actually I don't care about the other 2 and can perform all computations in Z/N'Z. Flag:

```python
from Crypto.Util.number import *

def decrypt(p1, p2, p3, e, c):
    N = p1*p2*p3
    phi = (p1-1)*(p2-1)*(p3-1)
    d = inverse(e, phi)
    p = pow(c,d,N)
    return long_to_bytes(p)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TMUCTF2021/Crypto/CommonFactor.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Crypto/CommonFactor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
