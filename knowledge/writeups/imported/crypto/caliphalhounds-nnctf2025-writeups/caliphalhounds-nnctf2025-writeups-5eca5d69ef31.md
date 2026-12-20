# Affinity

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AC7E37497F3168D`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: crypto/Affinity/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/crypto/Affinity/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Una sucesión de primos consecutivos no es necesariamente segura... pero si no sabes por dónde empezar, podría serlo.

## Concept

Una sucesión de primos consecutivos no es necesariamente segura... pero si no sabes por dónde empezar, podría serlo.

## Objective

Reproduce the documented solution for Affinity and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Archivos (command 2)
- Función `prevprime

## Tools

python, file, gmpy2, pycryptodome

## Phases

### analysis: Archivos

chall.py output.txt

```python
from Crypto.Util.number import getPrime
from gmpy2 import next_prime
from random import choice

with open("flag.txt", "rb") as file:
    flag = file.read()

p = getPrime(64)
primes = [p]

ct = bytes([(flag[0] + primes[0]) % 255])

for i in range(1, len(flag)):
    primes.append(next_prime(primes[-1]))
    ct += bytes([(flag[i] + primes[-1]) % 255])

with open("output.txt", "w") as file:
    file.write(f"ct = {str(ct)}\n")
    file.write(f"prime = {str(choice(primes))}\n")
```

**Expected:** output.

### analysis: Archivos (command 2)

chall.py output.txt

```python
ct = b'\x07y\xeeH\x9e\xf7>\xa2\x96X,q\x9b\xd5\xae\xfa\x13\x00MR\x9a\xca1(\x0cYi:{n\x9a\xe4'
prime = 15493274134600315037
```

**Expected:** output.

### analysis: Función `prevprime`

Existen librerías como gmpy que permiten la obtención del siguiente primo mientras que encontrar una que calcule el anterior no es tan sencillo. Por ejemplo, gmpy tiene la siguiente pull request y sympy tiene un método no muy optimizado, pero suficiente para el tamaño de estos primos. flag: <REDACTED_FLAG>

```python
from gmpy2 import next_prime
from sympy import prevprime

ct = b'\x07y\xeeH\x9e\xf7>\xa2\x96X,q\x9b\xd5\xae\xfa\x13\x00MR\x9a\xca1(\x0cYi:{n\x9a\xe4'
prime = 15493274134600315037

for i in range(len(ct) + 1):
    primes = [prime]

    for _ in range(i):
        primes.insert(0, prevprime(primes[0]))
    
    for _ in range(len(ct) - i):
        primes.append(next_prime(primes[-1]))
    
    m = b""
    for j in range(len(ct)):
        m += bytes([(ct[j] - primes[j]) % 255])
    print(m)
```

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `crypto/Affinity/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/crypto/Affinity/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
