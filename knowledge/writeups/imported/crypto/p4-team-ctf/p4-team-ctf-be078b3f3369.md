# John-Bull (crypto, 141p, 29 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3A6388DD0B8862B`
> Repository: p4-team/ctf
> Original path: 2018-11-24-asis-finals/crypto_john/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/crypto_john/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 11 24 Asis Finals
**Difficulty:** 

## Description

Public 2018 11 24 asis finals write-up for John-Bull (crypto, 141p, 29 solved).

## Concept

Public 2018 11 24 asis finals write-up for John-Bull (crypto, 141p, 29 solved).

## Objective

Reproduce the documented solution for John-Bull (crypto, 141p, 29 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, john, gmpy2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def make_key(k):
    while True:
        r = getRandomInteger(k) << 2
        p, q = r**2+r+1, r**2+3*r+1
        if gmpy.is_prime(p) * gmpy.is_prime(q):
            break
    pubkey = r**6 + 5*r**5 + 10*r**4 + 13*r**3 + 10*r**2 + 5*r + 1
    return pubkey

def encrypt(m, pubkey):
    return pow(bytes_to_long(m), pubkey, pubkey)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
r = int(gmpy2.iroot(n, 6)[0])
p, q = r ** 2 + r + 1, r ** 2 + 3 * r + 1
print(gmpy2.is_prime(p))
print(gmpy2.is_prime(q))
assert n == p ** 2 * q
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
enc = enc % (p * q)
e = p * p * q
fi = (p - 1) * (q - 1)
d = modinv(e, fi)
flag_p = gmpy2.powmod(enc, d, (p * q))
print(long_to_bytes(flag_p))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
d = modinv(n, lcm(p - 1, q - 1))
flag_p = gmpy2.powmod(enc, d, (p * q))
print(long_to_bytes(flag_p))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-11-24-asis-finals/crypto_john/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/crypto_john/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
