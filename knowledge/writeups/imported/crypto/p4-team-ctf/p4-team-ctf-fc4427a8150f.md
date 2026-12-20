# Primordial (Crypto, 171p, 25 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DDC4EB0A651FDA5`
> Repository: p4-team/ctf
> Original path: 2019-11-16-asis-finals/primordial/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/primordial/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2019 11 16 Asis Finals
**Difficulty:** 

## Description

Public 2019 11 16 asis finals write-up for Primordial (Crypto, 171p, 25 solved).

## Concept

Public 2019 11 16 asis finals write-up for Primordial (Crypto, 171p, 25 solved).

## Objective

Reproduce the documented solution for Primordial (Crypto, 171p, 25 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def gen_prime(nbit):
    while True:
        s = getPrime(36)
        a = primorial(getPrime(random.randint(7, 9)))
        b = primorial(getPrime(random.randint(2, 5)))
        for r in range(10**3, 3*10**3, 2):
            p = s * a // b - r
            if gmpy2.is_prime(p) and len(bin(p)[2:]) == nbit:
                return int(p)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
current_a = 2 ** 6 - 1
a = []
while len(bin(current_a)[2:]) <= 9:
    current_a = next_prime(current_a)
    a.append(current_a)
print(a)
current_b = 2 ** 1 - 2
b = []
while len(bin(current_b)[2:]) <= 5:
    current_b = next_prime(current_b)
    b.append(current_b)
print(b)
ps = [primorial(p, False) for p in a]
qs = [primorial(q, False) for q in b]
divs = []
for (p, q) in itertools.product(ps, qs):
    divs.append(p / q)
potential_divs = []
for d in divs:
    if 475 < len(bin(d)[2:]) < 478:
        potential_divs.append(d)
print(map(int, potential_divs))
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [157833473171036402557340887861918279894066895152614171872650217971188957505160728753634580242894723692077708152487421472942198886320563361989519L, 265796235513071835939791625686948223290731767183919871953306061941104069201525744225121420707540377151699132081108668768663225519768309440666057L]

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def decrypt_flag(N, ct, potential_divs):
    F. = PolynomialRing(Zmod(N), implementation='NTL')
    for d in potential_divs:
        print('testing',d)
        for r in range(10**3, 3*10**3, 2):
            poly = x * d - r
            poly = poly.monic()
            roots = poly.small_roots(beta=0.5,X=2**50)
            if len(roots)>0:
                print(roots)
                p = int(roots[0]*d-r)
                q = int(int(N)/int(p))
                phi = (p-1)*(q-1)
                print(phi)
                d = inverse_mod(65537,phi)
                decrypted = pow(ct,int(d),N)
                print(decrypted)
                return long_to_bytes(int(decrypted))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-11-16-asis-finals/primordial/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-11-16-asis-finals/primordial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
