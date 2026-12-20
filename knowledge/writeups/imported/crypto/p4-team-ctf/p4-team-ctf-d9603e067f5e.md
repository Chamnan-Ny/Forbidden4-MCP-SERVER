# Fractorization (crypto, 300p, 5 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE9DD16508946773`
> Repository: p4-team/ctf
> Original path: 2019-11-02-google-ctf/fractorization/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-02-google-ctf/fractorization/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 11 02 Google CTF
**Difficulty:** 

## Description

Public 2019 11 02 google ctf write-up for Fractorization (crypto, 300p, 5 solved).

## Concept

Public 2019 11 02 google ctf write-up for Fractorization (crypto, 300p, 5 solved).

## Objective

Reproduce the documented solution for Fractorization (crypto, 300p, 5 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d
0c 0e 7c 7e c8 a2 4c 4e 6d e3 9c 6d 1b c2 68 30
96 e7 52 3f 9a 7b 17 0a 19 2f 94 66 17 bd cc 0d

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
N = p*q
p = k*pattern+S

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
N = p*q = (k*pattern+S)*q = k*pattern*q + S*q
N - S*q = k*pattern*q
(N-S*q)/pattern = k*q

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
(N-S*q)/pattern ~= N/pattern - (S*q/pattern)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
p = getPrime(2048)
    k = random.randint(2 ** 255, 2 ** 256)
    pattern = 0x10000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000001000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000000010000000000000000000000000000000000000000000000000000000000000001
    q = gmpy2.next_prime(k * pattern + random.randint(0, 2 ** 256))
    S = q - k * pattern
    N = p * q
    print(math.log(N // pattern - k * p, 2))
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def solve(N, pattern):
    F. = PolynomialRing(Zmod(N), implementation='NTL')
    poly = x - N//pattern
    roots = poly.small_roots(beta=0.4, X=2**600)
    for root in roots:
        val =  root - N//pattern
        q0 = gcd(N,val)
        if q0 > 1:
            print(int(root).bit_length())
            print('q',q0)
            print('p',int(N)//int(q0))
            print(hex(int(N)//int(q0)))
            return True
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-02-google-ctf/fractorization/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-02-google-ctf/fractorization/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
