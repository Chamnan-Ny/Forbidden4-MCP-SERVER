# witches\ symmetric\ exam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0BEC373B8BC3AE6`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/witches_symmetric_exam/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/witches_symmetric_exam/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

crypto witch made a exam. The exam has to communicate with witch and saying secret spell correctly. Have fun ;) nc witches-symmetric-exam.seccon.games 8080 problem.py a9462eb7e3a634e2ca849d7f56c7a4f92d60c326

## Concept

Try to analyze the challenge file (problem.py) to understand what it does. The scripting language used is python3. PyCryptodome library. some library so this probably means that flag and secret_spell are meant to be unkown for players. secret_spell. The encryption works as follows: 1. The is encrypted with AES in GCM mode. GCM mode requires key and nonce. GCM mode, apart from ciphertext it also returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike ciphertext it's always 16 bytes long and cannot be used to decrypt oryginal message. It's worth mentioning that GCM (as well as OFB and CTR) mode doesn't require input length to be mupltiple of 16. 2.

## Objective

Reproduce the documented solution for witches\ symmetric\ exam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)
- Analysis (command 3)
- Running locally

## Tools

netcat, python, pwntools, strings, file, pycryptodome

## Phases

### analysis: Analysis

Try to analyze the challenge file (problem.py) to understand what it does. The scripting language used is python3. PyCryptodome library. some library so this probably means that flag and secret_spell are meant to be unkown for players. secret_spell. The encryption works as follows: 1. The is encrypted with AES in GCM mode. GCM mode requires key and nonce. GCM mode, apart from ciphertext it also returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike

```python3
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
```

**Expected:** returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike ciphertext it's always 16 bytes long and cannot be used to decrypt oryginal message.

### analysis: Analysis (command 2)

Try to analyze the challenge file (problem.py) to understand what it does. The scripting language used is python3. PyCryptodome library. some library so this probably means that flag and secret_spell are meant to be unkown for players. secret_spell. The encryption works as follows: 1. The is encrypted with AES in GCM mode. GCM mode requires key and nonce. GCM mode, apart from ciphertext it also returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike

```python3
from flag import flag, secret_spell
```

**Expected:** returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike ciphertext it's always 16 bytes long and cannot be used to decrypt oryginal message.

### analysis: Analysis (command 3)

Try to analyze the challenge file (problem.py) to understand what it does. The scripting language used is python3. PyCryptodome library. some library so this probably means that flag and secret_spell are meant to be unkown for players. secret_spell. The encryption works as follows: 1. The is encrypted with AES in GCM mode. GCM mode requires key and nonce. GCM mode, apart from ciphertext it also returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike

```python3
key = get_random_bytes(16)
nonce = get_random_bytes(16)
```

**Expected:** returns an authentication tag, which can only be computed by knowing data, key, and nonce, but unlike ciphertext it's always 16 bytes long and cannot be used to decrypt oryginal message.

### analysis: Running locally

For debugging I had to run problem.py locally. For this we need to provide some values for flag and secret_spell. You can create flag.py file or edit problem.py directly: It's also a good idea to replace random key, nonce, and iv with some constant values. This way encryption/decryption always give the same results and it makes debugging easier.

```python3
#  from flag import flag, secret_spell
secret_spell = bytes(16)
flag = b'<REDACTED_FLAG>'
```

### exploitation: Solution

The base idea for exploit is the same as for any AES padding oracle bug. You can find numerous explanations of how this attack works with CBC mode on the internet, for example here: Exploiting CBC Padding Oracles What's important to notice when writing an exploit is that, unlike CBC, OFB mode decryption encrypts IV and xors the result with first ciphertext block. This is unlike CBC mode which decrypts first ciphertext block and xors the result with IV. But because we control both the input to AE

```python3
from pwn import *

io = remote('witches-symmetric-exam.seccon.games', 8080)
io.recvuntil('ciphertext: ')

def ofb_padding_oracle(iv, data):
    assert len(iv) == 16, iv
    assert len(data) == 16, data
    io.sendline(iv.hex() + data.hex())
    io.recvuntil('ciphertext: ')
    line = io.recvline(keepends=False)
    if line == b"b'ofb error'":
        return False
    elif line == b"b'gcm error'":
        return True
    assert False, line

def encrypt_oracle(pt):
    iv = bytes(pt)
    data = bytearray(16)
    for idx in reversed(range(16)):
        padi = 16 - idx
        for x in range(256):
            data[idx] = x
            if ofb_padding_oracle(iv, data):
                break
        else:
            assert False, idx
        for idx2 in range(idx, 16):
            data[idx2] ^= padi ^ (padi + 1)
    return bytes(x ^ 0x11 for x in data)
```

**Expected:** gives us the means to encrypt any block we desire, and not decrypt.

### exploitation: Solution (command 2)

The base idea for exploit is the same as for any AES padding oracle bug. You can find numerous explanations of how this attack works with CBC mode on the internet, for example here: Exploiting CBC Padding Oracles What's important to notice when writing an exploit is that, unlike CBC, OFB mode decryption encrypts IV and xors the result with first ciphertext block. This is unlike CBC mode which decrypts first ciphertext block and xors the result with IV. But because we control both the input to AE

```python3
def encrypt_oracle(pt):
    iv = bytes(pt)
    data = bytearray(16)
    for idx in reversed(range(16)):
        padi = 16 - idx
        for x in range(256):
            data[idx] = x
            if ofb_padding_oracle(iv, data):
                if idx == 15:
                    data[idx-1] ^= 1
                    if not ofb_padding_oracle(iv, data):
                        continue
                break
        else:
            assert False, idx
        for idx2 in range(idx, 16):
            data[idx2] ^= padi ^ (padi + 1)
    return bytes(x ^ 0x11 for x in data)
```

**Expected:** gives us the means to encrypt any block we desire, and not decrypt.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/witches_symmetric_exam/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/witches_symmetric_exam/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
