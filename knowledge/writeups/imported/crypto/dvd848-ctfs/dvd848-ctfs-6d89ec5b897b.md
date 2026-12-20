# Double DES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA98C6A5BE78C230`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Double_DES.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Double_DES.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** picoCTF
**Difficulty:** 

## Description

I wanted an encryption service that's more secure than regular DES, but not as slow as 3DES... The flag is not in standard format.

## Concept

I wanted an encryption service that's more secure than regular DES, but not as slow as 3DES... The flag is not in standard format.

## Objective

Reproduce the documented solution for Double DES and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, pwntools, strings, pycryptodome

## Phases

### exploitation: Solution

We get the encrypted output of the flag. We are also allowed to encrypt our own input, which means that we are able to inspect an encrypted output for which we know the plaintext. Since the encryption scheme just encrypts the data twice using two keys, it is vulnerable to a Meet-in-the-middle attack: When trying to improve the security of a block cipher, a tempting idea is to encrypt the data several times using multiple keys. One might think this doubles or even n-tuples the security of the mul

```python
#!/usr/bin/python3 -u
from pwn import *

from Crypto.Cipher import DES
import itertools
import string

KEY_LEN = 6

def pad(msg):
    block_len = 8
    over = len(msg) % block_len
    pad = block_len - over
    return (msg + " " * pad).encode()

def double_decrypt(m, key1, key2):
    cipher2 = DES.new(key2, DES.MODE_ECB)
    dec_msg = cipher2.decrypt(m)

    cipher1 = DES.new(key1, DES.MODE_ECB)
    return cipher1.decrypt(dec_msg)

def all_possible_keys():
    return itertools.product(string.digits, repeat=KEY_LEN)

r = remote("mercury.picoctf.net", 1903)
r.recvline()
flag = r.recvlineS().strip()
log.info("Encrypted flag: {}".format(flag))

to_encrypt = b'a'
log.info("Trying to encrypt '{}'".format(to_encrypt))
r.sendlineafter("What data would you like to encrypt?", enhex(to_encrypt))
a_enc = r.recvlineS().strip()
log.info("Encrypted form: {}".format(a_enc))
a_enc = bytes.fromhex(a_enc)

a_padded = pad(to_encrypt.decode())

d = {}

with log.progress('Encrypting plaintext with all possible keys') as p:
    for k1 in all_possible_keys():
        k1 = pad("".join(k1))
        p.status("Key: {}".format(k1))
        cipher1 = DES.new(k1, DES.MODE_ECB)
        enc = cipher1.encrypt(a_padded)
        d[enc] = k1

with log.progress('Decrypting ciphertext with all possible keys') as p:
    for k2 in all_possible_keys():
        k2 = pad("".join(k2))
        p.status("Key: {}".format(k2))
        cipher2 = DES.new(k2, DES.MODE_ECB)
        dec = cipher2.decrypt(a_enc)
        if dec in d:
            k1 = d[dec]
            log.info("Found match, key1 = {}, key2 = {}".format(k1, k2))
            log.success(double_decrypt(unhex(flag), k1, k2))
            break
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/Double_DES]
└─$ python3 solve.py
[+] Opening connection to mercury.picoctf.net on port 1903: Done
[*] Encrypted flag: a47d8e5b366215bea6621ae98d347e7e02b22bae01beb596ead9f4fdbeb09629e12aade04cc8df1a
[*] Trying to encrypt 'b'a''
[*] Encrypted form: 00c9603b6bb1a03b
[+] Encrypting plaintext with all possible keys: Done
[+] Decrypting ciphertext with all possible keys: Done
[*] Found match, key1 = b'137731  ', key2 = b'004204  '
[+] cb120914153b84dbc68fedd574b395f2

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Double_DES.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Double_DES.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
