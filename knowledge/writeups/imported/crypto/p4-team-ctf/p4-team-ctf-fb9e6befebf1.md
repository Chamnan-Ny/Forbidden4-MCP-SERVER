# Curve12833227 (crypto, 150+37p, 12 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1B23BB96143D02B`
> Repository: p4-team/ctf
> Original path: 2018-12-08-hxp/crypto_curve12833227/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_curve12833227/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2018 12 08 Hxp
**Difficulty:** 

## Description

Public 2018 12 08 hxp write-up for Curve12833227 (crypto, 150+37p, 12 solved).

## Concept

Public 2018 12 08 hxp write-up for Curve12833227 (crypto, 150+37p, 12 solved).

## Objective

Reproduce the documented solution for Curve12833227 (crypto, 150+37p, 12 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
if u == w: 
    m = (3*u*w + 4*u + 1) * i(v+x)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
p = 2^128 - 33227
P. = GF(p)[]
f = x^3 + 2*x^2 + x
P = (4, 10)
Q = (104708042197107879674895393611622483404, 276453155315387771858614408885950682409)

f_ = f.subs(x=x-1)
print f_.factor() # 340282366920938463463374607431768178228

P_ = (P[0] +1, P[1])
Q_ = (Q[0] +1, Q[1])

t = GF(p)(340282366920938463463374607431768178228).square_root()
u = (P_[1] + t*P_[0])/(P_[1] - t*P_[0]) % p
v = (Q_[1] + t*Q_[0])/(Q_[1] - t*Q_[0]) % p

print v.log(u)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
k = 35996229751200732572713356533972460509
aes = AES.new(long_to_bytes(k).ljust(16, '\0'), AES.MODE_CBC, '\0'*16)
flag = "202bb05919b6f021d22a8baa7979ef6810761eb4c653b0fc5eebf2bc6ac6ecb052f887eedd075174abd884f84547df2d".decode("hex")
print(len(flag))
plaintext = aes.decrypt(flag)
print(plaintext)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-12-08-hxp/crypto_curve12833227/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_curve12833227/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
