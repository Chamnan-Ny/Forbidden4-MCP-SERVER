# Tyco

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAB5F6D4B128C87F`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Tyco/Tyco.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Tyco/Tyco.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The same message is encrypted twice under the same (N, e), once as r and once as r + d, and the offset d is published. This is the textbook Franklin–Reiter related-message attack.

## Concept

The same message is encrypted twice under the same (N, e), once as r and once as r + d, and the offset d is published. This is the textbook Franklin–Reiter related-message attack.

## Objective

Reproduce the documented solution for Tyco and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The challenge
- Attack

## Tools

python

## Phases

### analysis: The challenge

The same message is encrypted twice under the same (N, e), once as r and once as r + d, and the offset d is published. This is the textbook Franklin–Reiter related-message attack.

```python
N = getPrime(256) * getPrime(256)
e = getPrime(16)                 # e = 56263
r = bytes_to_long(flag.encode())
d = random.randrange(1, N)
t1 = pow(r, e, N)
t2 = pow(r + d, e, N)
print(N, e, d, t1, t2)
```

### exploitation: Attack

r is a common root of two polynomials over Z/NZ: So gcd(f1, f2) = x − r, which hands over the plaintext without factoring N.

Documented artifact:
f1(x) = x^e − t1
f2(x) = (x + d)^e − t2

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Tyco/Tyco.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Tyco/Tyco.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
