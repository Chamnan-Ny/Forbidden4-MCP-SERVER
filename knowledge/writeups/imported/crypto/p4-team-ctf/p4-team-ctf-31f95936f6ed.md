# Revolutional Secure Angou (crypto, 154p, 82 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36774CA331896458`
> Repository: p4-team/ctf
> Original path: 2018-09-01-tokyowesterns/crypto_rsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-01-tokyowesterns/crypto_rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2018 09 01 Tokyowesterns
**Difficulty:** 

## Description

Public 2018 09 01 tokyowesterns write-up for Revolutional Secure Angou (crypto, 154p, 82 solved).

## Concept

Public 2018 09 01 tokyowesterns write-up for Revolutional Secure Angou (crypto, 154p, 82 solved).

## Objective

Reproduce the documented solution for Revolutional Secure Angou (crypto, 154p, 82 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, openssl, gmpy2, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```ruby
require 'openssl'

e = 65537
while true
  p = OpenSSL::BN.generate_prime(1024, false)
  q = OpenSSL::BN.new(e).mod_inverse(p)
  next unless q.prime?
  key = OpenSSL::PKey::RSA.new
  key.set_key(p.to_i * q.to_i, e, nil)
  File.write('publickey.pem', key.to_pem)
  File.binwrite('flag.encrypted', key.public_encrypt(File.binread('flag')))
  break
end
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def sanity():
    p = gmpy2.next_prime(2 ** 256)
    while True:
        p = gmpy2.next_prime(p)
        e = 65537
        q = modinv(e, p)
        if gmpy2.is_prime(q):
            break
    n = p * q
    print(p)
    print(q)
    print(n)
    k = (q * e - 1) / p
    p_result = gmpy2.isqrt(n * e / k)
    print(k, 'p', p_result)
    assert p == p_result
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import codecs
import gmpy2

from Crypto.PublicKey import RSA

from crypto_commons.rsa.rsa_commons import modinv, rsa_printable

def main():
    with codecs.open("flag.encrypted", 'rb') as flag_file:
        ct = flag_file.read()
    with codecs.open("publickey.pem", 'r') as key_file:
        key = RSA.importKey(key_file.read())
        print(key.e, key.n)
    print(key.n * key.e)
    for k in range(1, 65537):
        p = gmpy2.isqrt(key.n * key.e / k)
        if gmpy2.is_prime(p):
            q = key.n / p
            fi = (p - 1) * (q - 1)
            d = modinv(key.e, fi)
            pt = rsa_printable(ct, d, key.n)
            if "TWCTF" in pt:
                print(k, pt)
                break
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-09-01-tokyowesterns/crypto_rsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-01-tokyowesterns/crypto_rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
