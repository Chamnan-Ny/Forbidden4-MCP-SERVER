# mruonline - The Trojan War (AES-128-CBC + RSA + ROT13)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E0880CFE0CABF87`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/MRU-Online/Crypto/mru_trojan_war.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_trojan_war.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Archive
**Difficulty:** 

## Description

CTF: mruonline Category: crypto Challenge: The Trojan War Files: AES.py, rsa.py, The Odyssey/Flag.txt

## Concept

CTF: mruonline Category: crypto Challenge: The Trojan War Files: AES.py, rsa.py, The Odyssey/Flag.txt

## Objective

Reproduce the documented solution for mruonline - The Trojan War (AES-128-CBC + RSA + ROT13) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1: AES-128-CBC
- Part 2: RSA Fermat Factorization

## Tools

python

## Phases

### analysis: Part 1: AES-128-CBC

Ciphertext hex (96 bytes), key=odysseus_journey, IV=Princess\0... Decrypts to a Google Drive link containing The Odyssey.zip.

```python
cipher = AES.new(b"odysseus_journey", AES.MODE_CBC, b"Princess".ljust(16, b"\0"))
pt = unpad(cipher.decrypt(bytes.fromhex(cipher_hex)), 16)
```

### analysis: Part 2: RSA Fermat Factorization

n (1024-bit) has p,q close together → Fermat's method: Decrypts to Princess (confirms the AES IV).

```python
a = isqrt(n)
while True:
    b2 = a*a - n
    b = isqrt(b2)
    if b*b == b2:
        p, q = a+b, a-b
        break
    a += 1
```

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/MRU-Online/Crypto/mru_trojan_war.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/MRU-Online/Crypto/mru_trojan_war.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
