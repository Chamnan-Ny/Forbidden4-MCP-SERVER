# Compress and Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13D2BBA184CB794A`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Crypto/CompressAndAttack.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Crypto/CompressAndAttack.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

We get access to an oracle where we can give some input m and we get back Enc(k, compress(flag + m)) where k is a random key (changes across oracle calls) and Enc is the encryption procedure of the stream cipher Salsa20. We will not be able to guess the key or the plaintext by breaking Salsa20 (as it seems secure, and I don't know a same plaintext different key attack). So we will attack the compression scheme.

## Concept

Reproduce the documented solution for Compress and Attack and recover the flag.

## Objective

Reproduce the documented solution for Compress and Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

netcat, python, pwntools, strings, file, pycryptodome

## Phases

### exploitation: Solution

I test my idea locally. I input a dummy flag  and launch the program. If I input no m, I get back a length of 27 bytes. Now if I input <REDACTED_FLAG>

```python
from pwn import *
import string

sh = remote("mercury.picoctf.net", 2431)

def oracle(text):
    sh.recvuntil("encrypted:")
    sh.sendline(text)
    sh.recvline()
    sh.recvline()
    return int(sh.recvline().decode())

known = "<REDACTED_FLAG>":
    for c in string.printable:
        if oracle(known + c) == length:
            known += c
            current = c
            print(c, end="")
            break
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Crypto/CompressAndAttack.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Crypto/CompressAndAttack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
