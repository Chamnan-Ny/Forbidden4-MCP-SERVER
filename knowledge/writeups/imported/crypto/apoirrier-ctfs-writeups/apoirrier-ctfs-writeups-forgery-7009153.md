# Forgery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6728071F0ED69BB`
> Repository: apoirrier/CTFs-writeups
> Original path: CSAWQual2021/crypto/Forgery.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/Forgery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CSAWQual 2021
**Difficulty:** 

## Description

We are given the following Python file: By reading it, we see that to get the flag we need to forge a signature for a string containing Cisco, Felicity or both. Let's have a closer look at the signature system. The system generates a 1024-bit prime p, selects a generator g = 3 and generates a private key x. The public key is y = g^x. For signing a message m, the message is first masked and only the 1024 least significant bits are kept. The signature is then computed as follows, by choosing a random value k: and verification is performed by checking if g^m == y^r * r^s [p].

## Concept

Reproduce the documented solution for Forgery and recover the flag.

## Objective

Reproduce the documented solution for Forgery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

netcat, python, pwntools, file, pycryptodome

## Phases

### exploitation: Solution

This cryptosystem reminds us of the ElGamal signature scheme, except that instead of hashing the message it is only masked. With a quick Google search for vulnerabilities on the ElGamal signature scheme without hash, we find a thesis by Chan. Section 3.2 shows how the ElGamal scheme without hash is not secure as we can derive forgeries from already formed signatures, and even create a forgery out of nothing by doing as follows: Select integers B, C and compute: What we can thus do is to forge su

Documented artifact:
r' = g^B * y^C [p]
s' = -r'C [p-1]
m' = -r'B/C [p-1]

### exploitation: Solution (command 2)

This cryptosystem reminds us of the ElGamal signature scheme, except that instead of hashing the message it is only masked. With a quick Google search for vulnerabilities on the ElGamal signature scheme without hash, we find a thesis by Chan. Section 3.2 shows how the ElGamal scheme without hash is not secure as we can derive forgeries from already formed signatures, and even create a forgery out of nothing by doing as follows: Select integers B, C and compute: What we can thus do is to forge su

```python
from pwn import *
from Crypto.Util.number import *

sh = remote("crypto.chal.csaw.io", 5006)
sh.recvuntil("(p,g,y): ")
data = sh.recvline().decode()
data = [int(x) for x in data.split(" ")]
p,g,y = data[0],data[1],data[2]

r = g*y % p
s = (-r) % (p-1)
m = (-r) % (p-1)

signed_message = b"Cisco".hex() + long_to_bytes(m).hex().rjust(1024//4, "0")
sh.recvuntil("Answer:")
sh.sendline(signed_message)
sh.recvuntil("r:")
sh.sendline(str(r))
sh.recvuntil("s:")
sh.sendline(str(s))
sh.interactive()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `CSAWQual2021/crypto/Forgery.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/Forgery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
