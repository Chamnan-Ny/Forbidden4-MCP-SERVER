# Sum-O-Primes picoCTF 2022 Solution - picoctf 2022 sum o primes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-515AC85A2B6BC6EC`
> Repository: url/picoctfsolutions-com-7605b14174
> Original path: https://picoctfsolutions.com/picoctf-2022-sum-o-primes
> Source: https://picoctfsolutions.com/picoctf-2022-sum-o-primes
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

An RSA challenge leaks both the product N = p*q (the modulus) and the sum S = p+q of the two primes. With both N and S, you can recover p and q by solving a simple quadratic equation.

## Concept

An RSA challenge leaks both the product N = p*q (the modulus) and the sum S = p+q of the two primes. With both N and S, you can recover p and q by solving a simple quadratic equation.

## Objective

Apply the documented picoctf 2022 sum o primes technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- An RSA challenge leaks both the product N = p*q (the modulus) and the sum S = p+q of the two primes. With both N and S, you can recover p and q by solving a simple quadratic equati
- picoctf 2022 sum o primes

## Tools

netcat, python, pwntools

## Phases

### analysis: Recognize picoctf 2022 sum o primes

An RSA challenge leaks both the product N = p*q (the modulus) and the sum S = p+q of the two primes. With both N and S, you can recover p and q by solving a simple quadratic equation.

### exploitation: picoctf 2022 sum o primes

Apply the documented picoctf 2022 sum o primes technique with challenge-specific parameters and inspect the result.

```bash
nc
 saturn.picoctf.net
```

### analysis: picoctf 2022 sum o primes (implementation 2)

Apply the documented picoctf 2022 sum o primes technique with challenge-specific parameters and inspect the result.

```python
python3 
-
 <<
'PY'

from
 pwn 
import
 remote

r 
=
 remote(
'saturn.picoctf.net'
, 
0
)  
# replace 0 with the instance port

s 
=
 int
(r.recvline_contains(
b
'x ='
).split(
b
'='
)[
1
].strip(), 
16
)

n 
=
 int
(r.recvline_contains(
b
'n ='
).split(
b
'='
)[
1
].strip(), 
16
)

c 
=
 int
(r.recvline_contains(
b
'c ='
).split(
b
'='
)[
1
].strip(), 
16
)

print
(s, n, c)

PY
```

## Source

- Repository: `url/picoctfsolutions-com-7605b14174`
- Path: `https://picoctfsolutions.com/picoctf-2022-sum-o-primes`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-sum-o-primes

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
