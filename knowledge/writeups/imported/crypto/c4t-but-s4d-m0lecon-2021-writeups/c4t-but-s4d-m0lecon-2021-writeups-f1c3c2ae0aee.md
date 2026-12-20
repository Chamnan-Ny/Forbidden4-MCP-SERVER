# m0leCon CTF 2021 Teaser — Obscurity

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D5CC273C0A57924`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: crypto/Obscurity/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Obscurity/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The first variant of the challenge. It has a bug, which leads to an unintended solution. I will describe it briefly. So, here is an encryption server. It reads some data from user and XORs (data + flag) with some keystream. The data length is limited by 1000 bytes. Obviously, we don't want to waste our time to XOR it backward, so we will send only zero bytes. We won't look at the keystream generation, let's just try to encrypt something. Our goal is to find a period of the keystream. The server code checks it, but it does it wrong. We will enumerate all keystream suffixes from longest to shortest and count its occurrences: Run this code several times and see the occurence: There are repeatin

## Concept

The first variant of the challenge. It has a bug, which leads to an unintended solution. I will describe it briefly. So, here is an encryption server. It reads some data from user and XORs (data + flag) with some keystream. The data length is limited by 1000 bytes. Obviously, we don't want to waste our time to XOR it backward, so we will send only zero bytes. We won't look at the keystream generation, let's just try to encrypt something. Our goal is to find a period of the keystream. The server code checks it, but it does it wrong. We will enumerate all keystream suffixes from longest to shortest and count its occurrences: Run this code several times and see the occurence: There are repeatin

## Objective

Reproduce the documented solution for m0leCon CTF 2021 Teaser — Obscurity and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

The first variant of the challenge. It has a bug, which leads to an unintended solution. I will describe it briefly. So, here is an encryption server. It reads some data from user and XORs (data + flag) with some keystream. The data length is limited by 1000 bytes. Obviously, we don't want to waste our time to XOR it backward, so we will send only zero bytes. We won't look at the keystream generation, let's just try to encrypt something. Our goal is to find a period of the keystream. The server

```python
# send the plaintext to the server and read ciphertext
def encrypt_data(plaintext):
    ...
    return ciphertext

plaintext = b'\x00' * 1000
ciphertext = encrypt_data(plaintext)
keystream = bytes_to_bit_string(ciphertext[:1000])

for start in range(1, len(keystream)):
    suffix = keystream[start:]

    if keystream.count(suffix) > 1:
        print(keystream.replace(suffix, '_' * len(suffix)))
        break
```

### exploitation: Solution (command 2)

The first variant of the challenge. It has a bug, which leads to an unintended solution. I will describe it briefly. So, here is an encryption server. It reads some data from user and XORs (data + flag) with some keystream. The data length is limited by 1000 bytes. Obviously, we don't want to waste our time to XOR it backward, so we will send only zero bytes. We won't look at the keystream generation, let's just try to encrypt something. Our goal is to find a period of the keystream. The server

Documented artifact:
10______________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________
________________________________________________________________________________________________________________________________________________________________________________

### exploitation: Solution (command 3)

The first variant of the challenge. It has a bug, which leads to an unintended solution. I will describe it briefly. So, here is an encryption server. It reads some data from user and XORs (data + flag) with some keystream. The data length is limited by 1000 bytes. Obviously, we don't want to waste our time to XOR it backward, so we will send only zero bytes. We won't look at the keystream generation, let's just try to encrypt something. Our goal is to find a period of the keystream. The server

```python
plaintext = b'\x00' * 1000
ciphertext = encrypt_data(plaintext)
keystream = bytes_to_bit_string(ciphertext[:1000])
encrypted_flag = bytes_to_bit_string(ciphertext[1000:])

for start in range(1, len(keystream)):
    suffix = keystream[start:]

    if keystream.count(suffix) > 1:
        index = keystream.find(suffix)
        key = keystream[index + len(suffix):]
        flag = xor_bit_strings(encrypted_flag, key)
        print(bit_string_to_bytes(flag))
```

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `crypto/Obscurity/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Obscurity/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
