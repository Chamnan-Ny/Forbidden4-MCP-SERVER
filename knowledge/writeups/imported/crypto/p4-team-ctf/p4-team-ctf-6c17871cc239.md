# Daring (misc, 100+50p, 30 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7A38E5BDC67D0A3`
> Repository: p4-team/ctf
> Original path: 2018-12-08-hxp/crypto_daring/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_daring/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 12 08 Hxp
**Difficulty:** 

## Description

Public 2018 12 08 hxp write-up for Daring (misc, 100+50p, 30 solved).

## Concept

Public 2018 12 08 hxp write-up for Daring (misc, 100+50p, 30 solved).

## Objective

Reproduce the documented solution for Daring (misc, 100+50p, 30 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, gmpy2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#!/usr/bin/env python3
import os
from Crypto.Cipher import AES
from Crypto.Hash import SHA256
from Crypto.Util import Counter
from Crypto.PublicKey import RSA

flag = open('flag.txt', 'rb').read().strip()

key = RSA.generate(1024, e=3)
open('pubkey.txt', 'w').write(key.publickey().exportKey('PEM').decode() + '\n')
open('rsa.enc', 'wb').write(pow(int.from_bytes(flag.ljust(128, b'\0'), 'big'), key.e, key.n).to_bytes(128, 'big'))

key = SHA256.new(key.exportKey('DER')).digest()
open('aes.enc', 'wb').write(AES.new(key, AES.MODE_CTR, counter=Counter.new(128)).encrypt(flag))
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
flag.ljust(128, b'\0')
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
new_ct = ct * pow(modinv(256, n) ** padding_len, e, n)
new_ct %= n
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
for i in range(256):
    potential_pt, is_cube = gmpy2.iroot(new_ct + (n * i), e)
    if is_cube:
        print(i, long_to_bytes(potential_pt))
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-12-08-hxp/crypto_daring/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-12-08-hxp/crypto_daring/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
