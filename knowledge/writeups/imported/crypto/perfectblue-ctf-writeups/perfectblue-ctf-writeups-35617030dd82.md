# login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE9AD639A82C704F`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/0ctf-2022/login/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/0ctf-2022/login/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** 2022
**Difficulty:** 

## Description

Public 2022 write-up for login.

## Concept

Reproduce the documented solution for login and recover the flag.

## Objective

Reproduce the documented solution for login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def login(x): # x and y are -1/+1 polynomials here
    Zx. = Z[]
    R = Zx.quotient(1 + x**2048)
    result = (R(y) * R(x))
    if result[0] == 2048:
        return 'success'
    else:
        return "fail, but here's a leak: ", result
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def auth_for_passwd(y): # x and y are lists of bits here
    # multiplication mod `x^n+1` is basically a just cyclic convolution
    y = [0]*N
    for i in range(N):
        x[(n-i)%n] = y[i]
    for i in range(1, N):
        x[i] ^= 1 # flip signs due to RLWE modulus being `x^n+1` and not `x^n-1`
    return y
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/0ctf-2022/login/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/0ctf-2022/login/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
