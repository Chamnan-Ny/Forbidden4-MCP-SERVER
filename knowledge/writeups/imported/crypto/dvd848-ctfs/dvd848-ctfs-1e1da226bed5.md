# RSAaaay

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-309D83BC6D0079C0`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/RSAaaay.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/RSAaaay.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

Hey, you're a hacker, right? I think I am too, look at what I made! (2531257, 43) My super secret message: 906851 991083 1780304 2380434 438490 356019 921472 822283 817856 556932 2102538 2501908 2211404 991083 1562919 38268 Problem is, I don't remember how to decrypt it... could you help me out?

## Concept

Hey, you're a hacker, right? I think I am too, look at what I made! (2531257, 43) My super secret message: 906851 991083 1780304 2380434 438490 356019 921472 822283 817856 556932 2102538 2501908 2211404 991083 1562919 38268 Problem is, I don't remember how to decrypt it... could you help me out?

## Objective

Reproduce the documented solution for RSAaaay and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, gmpy2

## Phases

### exploitation: Solution:

The description mentions RSA, and we get a number pair, so the trivial interpretation is as a public key: (N, e). However, N is usually the product of two very large prime numbers (p, q), making it hard to factorize. In our case, N is very small, and a simple brute-force algorithm can factorize it into two prime numbers: Now that we have p and q, we can use them to try and decrypt the ciphertext (a.k.a. c). It's not very clear what c is, though. Is it one long number with spaces in the middle, o

```python
def rsa_decrypt(p, q, e, c):
    n = p * q
    ph = (p - 1) * (q - 1)
    d = gmpy2.invert(e, ph)
    plaintext = pow(c, d, n)
    return int(plaintext)
```

**Expected:** >>> def get_prime_factors(n):
...     # https://stackoverflow.com/a/22808285/10957683
...     i = 2
...     factors = []
...     while i * i  1:
...         factors.append(n)
...     return factors
...
>>> get_prime_factors(2531257)
[509, 4973]

### exploitation: Solution: (command 2)

The description mentions RSA, and we get a number pair, so the trivial interpretation is as a public key: (N, e). However, N is usually the product of two very large prime numbers (p, q), making it hard to factorize. In our case, N is very small, and a simple brute-force algorithm can factorize it into two prime numbers: Now that we have p and q, we can use them to try and decrypt the ciphertext (a.k.a. c). It's not very clear what c is, though. Is it one long number with spaces in the middle, o

```python
>>> rsa_decrypt(509, 4973, 43, 906851)
103
```

**Expected:** >>> def get_prime_factors(n):
...     # https://stackoverflow.com/a/22808285/10957683
...     i = 2
...     factors = []
...     while i * i  1:
...         factors.append(n)
...     return factors
...
>>> get_prime_factors(2531257)
[509, 4973]

### exploitation: Solution: (command 3)

The description mentions RSA, and we get a number pair, so the trivial interpretation is as a public key: (N, e). However, N is usually the product of two very large prime numbers (p, q), making it hard to factorize. In our case, N is very small, and a simple brute-force algorithm can factorize it into two prime numbers: Now that we have p and q, we can use them to try and decrypt the ciphertext (a.k.a. c). It's not very clear what c is, though. Is it one long number with spaces in the middle, o

```python
>>> rsa_decrypt(509, 4973, 43, 991083)
105103
```

**Expected:** >>> def get_prime_factors(n):
...     # https://stackoverflow.com/a/22808285/10957683
...     i = 2
...     factors = []
...     while i * i  1:
...         factors.append(n)
...     return factors
...
>>> get_prime_factors(2531257)
[509, 4973]

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/RSAaaay.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/RSAaaay.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
