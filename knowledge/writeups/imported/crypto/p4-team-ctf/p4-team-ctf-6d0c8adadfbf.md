# Ps and Qs (Crypto, 200p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C23AD3ABD3CEDC6C`
> Repository: p4-team/ctf
> Original path: 2017-12-09-seccon-quals/crypto_ps_and_qs/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/crypto_ps_and_qs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2017 12 09 Seccon Quals
**Difficulty:** 

## Description

Public 2017 12 09 seccon quals write-up for Ps and Qs (Crypto, 200p).

## Concept

Public 2017 12 09 seccon quals write-up for Ps and Qs (Crypto, 200p).

## Objective

Reproduce the documented solution for Ps and Qs (Crypto, 200p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import codecs
from Crypto.PublicKey import RSA
from crypto_commons.rsa.rsa_commons import gcd

def read_key(filename):
    with codecs.open(filename, "r") as input_file:
        data = input_file.read()
        pub = RSA.importKey(data)
        print(pub.e, pub.n)
    return pub

def main():
    pub1 = read_key("pub1.pub")
    pub2 = read_key("pub2.pub")
    p = gcd(pub1.n, pub2.n)
    print(p)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import codecs
from Crypto.Util.number import long_to_bytes
from crypto_commons.generic import bytes_to_long
from crypto_commons.rsa.rsa_commons import gcd, get_fi_distinct_primes, modinv

def read_ct():
    with codecs.open("cipher", "rb") as input_file:
        data = input_file.read()
        print(len(data))
        msg = bytes_to_long(data)
    return msg

p = gcd(pub1.n, pub2.n)
print(p)
q1 = pub1.n / p
q2 = pub2.n / p
print(p, q1)
print(p, q2)
msg = read_ct()

d1 = modinv(pub1.e, get_fi_distinct_primes([p, q1]))
d2 = modinv(pub2.e, get_fi_distinct_primes([p, q2]))

first = pow(msg, d1, pub1.n)
print(long_to_bytes(first))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-12-09-seccon-quals/crypto_ps_and_qs/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/crypto_ps_and_qs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
