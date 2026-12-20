# triple-secure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85C052566307AF07`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF_redpwn/triple-secure.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/triple-secure.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

To get the flag, you must break RSA not once, but three times! Two files were attached: encrypt.py: public-key.txt:

## Concept

To get the flag, you must break RSA not once, but three times! Two files were attached: encrypt.py: public-key.txt:

## Objective

Reproduce the documented solution for triple-secure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, gmpy2, pycryptodome

## Phases

### exploitation: Solution

We can see from the script implementation that the flag is RSA-encrypted three times with three different modulus keys. However, the keys are created by just three random prime numbers, and every modulus value shares a prime with another modulus value. Therefore, it's trivial to factor the modulus to prime factors using the GCD of two modulus values. Once we have the prime factors of each modulus, it's trivial to decrypt RSA by the book - we just need to recursively apply RSA decryption for thre

```python
from gmpy2 import *

def decrypt(c, p, q, e):
     ph = (p-1)*(q-1)
     d = invert(e, ph)
     return pow(c, d, p*q)

params = {}
with open("public-key.txt") as f:
    for line in f:
        line = line.rstrip()
        name, value = line.split(":")
        params[name] = mpz(int(value))

p = gcd(params["n1"], params["n2"])
q = gcd(params["n1"], params["n3"])
r = gcd(params["n2"], params["n3"])

assert(p * q == params["n1"])
assert(p * r == params["n2"])
assert(q * r == params["n3"])

a1 = decrypt(params["c"], q, r, params["e"])
a2 = decrypt(a1, p, r, params["e"])
a3 = decrypt(a2, p, q, params["e"])

print(bytes.fromhex(format(a3, 'x')).decode("ascii"))
```

### exploitation: Solution (command 2)

We can see from the script implementation that the flag is RSA-encrypted three times with three different modulus keys. However, the keys are created by just three random prime numbers, and every modulus value shares a prime with another modulus value. Therefore, it's trivial to factor the modulus to prime factors using the GCD of two modulus values. Once we have the prime factors of each modulus, it's trivial to decrypt RSA by the book - we just need to recursively apply RSA decryption for thre

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/triple-secure]
└─$ python3 solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF_redpwn/triple-secure.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF_redpwn/triple-secure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
