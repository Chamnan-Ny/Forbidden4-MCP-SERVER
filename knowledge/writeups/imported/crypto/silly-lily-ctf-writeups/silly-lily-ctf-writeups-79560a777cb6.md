# RSA2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FF30FFAEC3D78F2`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_UTCTF/Crypto/RSA2/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_UTCTF/Crypto/RSA2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2025 UTCTF
**Difficulty:** 

## Description

Due to a national shortage of primes, the US Department of Agriculture is rationing all citizens to a limit of one generated prime number per CTF challenge. Challenge Files: rsa.txt

## Concept

Due to a national shortage of primes, the US Department of Agriculture is rationing all citizens to a limit of one generated prime number per CTF challenge. Challenge Files: rsa.txt

## Objective

Reproduce the documented solution for RSA2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Factoring n
- Factoring n (command 2)
- Factoring n (command 3)
- Flag

## Tools

python

## Phases

### analysis: Factoring n

In an RSA Cryptosystem, the encryption formula is: If the special condition $n = p^{2}$ is satisfied, we have: Now to compute the decryption key we have: And since $p$ and $p-1$ are relatively prime, we can use the Chinese Remainder Theorem to find a $d$ that satisfies the system of congruences: Now do decrypt we have:

Documented artifact:
c \equiv m^{e} \pmod{n}

### analysis: Factoring n (command 2)

In an RSA Cryptosystem, the encryption formula is: If the special condition $n = p^{2}$ is satisfied, we have: Now to compute the decryption key we have: And since $p$ and $p-1$ are relatively prime, we can use the Chinese Remainder Theorem to find a $d$ that satisfies the system of congruences: Now do decrypt we have:

Documented artifact:
\phi(n) = \phi(p^{2}) = p^{2}-p^{2-1} = p^{2}-p = p(p-1)

### analysis: Factoring n (command 3)

In an RSA Cryptosystem, the encryption formula is: If the special condition $n = p^{2}$ is satisfied, we have: Now to compute the decryption key we have: And since $p$ and $p-1$ are relatively prime, we can use the Chinese Remainder Theorem to find a $d$ that satisfies the system of congruences: Now do decrypt we have:

Documented artifact:
\<REDACTED_FLAG>{2}
d \equiv e^{-1} \<REDACTED_FLAG>
\<REDACTED_FLAG>

### flag_recovery: Flag

<REDACTED_FLAG>

```python
# soln.py
p = nth_root(n,2)
phi = p*(p-1)

d1 = mod_inverse(e,p)
d2 = mod_inverse(e,p-1)
d = chinese_remainder_theorem([d1,d2],[p,p-1])

m = pow(c,d,n)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_UTCTF/Crypto/RSA2/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_UTCTF/Crypto/RSA2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
