# nani desu ka??

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF1448E0F6688FBD`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/nani_desu_ka.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/nani_desu_ka.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

この暗号は何ですか？ A binary ciphertext file and a Python script were attached.

## Concept

この暗号は何ですか？ A binary ciphertext file and a Python script were attached.

## Objective

Reproduce the documented solution for nani desu ka?? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution

The title means "what is (it)?" and the description translates to "What is this cipher?". Let's inspect the binary file: Not much we can take from there. However, from the Python file we see that the plaintext was encrypted with DES-OFB. Searching for vulnerabilities regarding this encryption method, we find a similar challenge which was solved by trying to decrypt the message with some weak keys: Let's try them all: Output:

```bash
root@kali:/media/sf_CTFs/technion/nani_desu_ka# xxd ciphertext
00000000: 29e5 ff03 571f 4ba6 1013 5b52 4356 135e  )...W.K...[RCV.^
00000010: 1daa e40f 1255 42a8 5054 0917 5240 4752  .....UB.PT..R@GR
00000020: 0de2 fe0e 181b 5ff0 6e44 0003 5a6c 5804  ......_.nD..ZlX.
00000030: 17d5 f402 0400 59fc                      ......Y.
```

**Expected:** we see that the plaintext was encrypted with DES-OFB.

### exploitation: Solution (command 2)

The title means "what is (it)?" and the description translates to "What is this cipher?". Let's inspect the binary file: Not much we can take from there. However, from the Python file we see that the plaintext was encrypted with DES-OFB. Searching for vulnerabilities regarding this encryption method, we find a similar challenge which was solved by trying to decrypt the message with some weak keys: Let's try them all: Output:

Documented artifact:
0x0000000000000000
0xFFFFFFFFFFFFFFFF
0xE1E1E1E1F0F0F0F0
0x1E1E1E1E0F0F0F0F

**Expected:** we see that the plaintext was encrypted with DES-OFB.

### exploitation: Solution (command 3)

The title means "what is (it)?" and the description translates to "What is this cipher?". Let's inspect the binary file: Not much we can take from there. However, from the Python file we see that the plaintext was encrypted with DES-OFB. Searching for vulnerabilities regarding this encryption method, we find a similar challenge which was solved by trying to decrypt the message with some weak keys: Let's try them all: Output:

```python
import nani
import string, binascii

WEAK_KEYS = [b'\x00\x00\x00\x00\x00\x00\x00\x00', b'\x1E\x1E\x1E\x1E\x0F\x0F\x0F\x0F',
             b'\xE1\xE1\xE1\xE1\xF0\xF0\xF0\xF0', b'\xFF\xFF\xFF\xFF\xFF\xFF\xFF\xFF']

with open('ciphertext','rb') as f:
    ciphertext = f.read()
    for key in WEAK_KEYS:
        plaintext = nani.decrypt(ciphertext, key, nani.iv)
        if (all(c in string.printable for c in plaintext)):
            print("Key: {}".format(binascii.hexlify(key)))
            print ("Text: {}".format(plaintext))
```

**Expected:** we see that the plaintext was encrypted with DES-OFB.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/nani_desu_ka.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/nani_desu_ka.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
