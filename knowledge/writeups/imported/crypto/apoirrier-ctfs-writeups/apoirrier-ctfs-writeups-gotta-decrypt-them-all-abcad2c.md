# Gotta Decrypt Them All

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-886EFCF1D255C146`
> Repository: apoirrier/CTFs-writeups
> Original path: CSAWQual2021/crypto/GottaDecryptThemAll.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/GottaDecryptThemAll.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CSAWQual 2021
**Difficulty:** 

## Description

We're using CyberChef to decrypt the first message. The magic tool allows us to discover the different encodings used: morse code, decimal encoding, base64. After those encodings, we are greeted with an RSA instance, which has the following particularities: N is much bigger than c and e=3. Therefore probably the mod part in the encryption scheme has not been used, and we can just compute the cube root of the ciphertext to retrieve the plaintext. Finally we need to perform a ROT13 on the string. We automate all this using Python: Flag: <REDACTED_FLAG>

## Concept

Reproduce the documented solution for Gotta Decrypt Them All and recover the flag.

## Objective

Reproduce the documented solution for Gotta Decrypt Them All and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools, cyberchef, pycryptodome

## Phases

### exploitation: Solution

We're using CyberChef to decrypt the first message. The magic tool allows us to discover the different encodings used: morse code, decimal encoding, base64. After those encodings, we are greeted with an RSA instance, which has the following particularities: N is much bigger than c and e=3. Therefore probably the mod part in the encryption scheme has not been used, and we can just compute the cube root of the ciphertext to retrieve the plaintext. Finally we need to perform a ROT13 on the string.

```python
from pwn import *
import morse
import base64
from Crypto.Util.number import *
import codecs

def find_cube_root(n):
    lo = 0
    hi = 1 << ((n.bit_length() + 2) // 3)
    while lo < hi:
        mid = (lo+hi)//2
        if mid**3 < n:
            lo = mid+1
        else:
            hi = mid
    return lo

sh = remote("crypto.chal.csaw.io", 5001)

def decode():
    sh.recvuntil("mean?")
    x = sh.recvline()
    x = sh.recvline().decode().strip().replace("/", " ")

    x = morse.decrypt(x)

    x = "".join([chr(int(c)) for c in x.split(" ")])

    x = base64.b64decode(x).decode()

    c = int(x.split("=")[3])
    x = long_to_bytes(find_cube_root(c)).decode()

    x = codecs.encode(x, 'rot_13')
    print(x)

    sh.sendline(x)
    print(sh.recvline().decode())

for i in range(6):
    decode()
sh.interactive()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `CSAWQual2021/crypto/GottaDecryptThemAll.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/GottaDecryptThemAll.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
