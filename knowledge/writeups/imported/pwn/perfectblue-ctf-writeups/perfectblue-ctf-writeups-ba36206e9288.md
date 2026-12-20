# leaky block cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA4F8FE01FD241F4`
> Repository: perfectblue/ctf-writeups
> Original path: 2021/plaidctf-2021/leaky-block-cipher/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/plaidctf-2021/leaky-block-cipher/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Public 2021 write-up for leaky block cipher.

## Concept

Public 2021 write-up for leaky block cipher.

## Objective

Reproduce the documented solution for leaky block cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

pwntools, radare2, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
class LeakyBlockCipher:
    def __init__(self, key = None):
        if key is None:
            key = secrets.token_bytes(16)
        self.key = key
        self.aes = AES.new(key, AES.MODE_ECB)
        self.H = self.aes.encrypt(bytes(16))
    def encrypt(self, iv, data):
        assert len(iv) == 16
        assert len(data) % 16 == 0
        ivi = int.from_bytes(iv, "big")
        cip = bytes()
        tag = bytes(16)
        for i in range(0,len(data),16):
            cntr = ((ivi + i // 16 + 1) % 2**128).to_bytes(16, byteorder="big")
            block = data[i:i+16]
            enced = self.aes.encrypt(xor(cntr, block))
            cip += enced
            tag = xor(tag, enced)
            tag = gf128(tag, self.H)
        tag = xor(tag, self.aes.encrypt(iv))
        return cip, tag
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
print("start")
F. = GF(2)[]
G = GF(2^128, name='a', modulus=x^128+x^7+x^2+x+1)
R.=PolynomialRing(F)

while True:
    tag = G.fetch_int(int(input("tag = "), 16))
    partial = G.fetch_int(int(input("partial enc iv = "), 16)  1:
            ans.append(i)
    print(ans)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
from pwn import *
import subprocess
import random

context.log_level = 'debug'

r2 = process(['sage', 'solver.sage'])

while True:
    r = remote('leaky.pwni.ng', 1337)
    target = r.recvuntil('\n').strip().decode()
    t = subprocess.check_output(['hashcash', '-mb21', target])
    r.send(t)

    for _ in range(20):
        r.recvuntil('iv = ')
        iv = bytes.fromhex(r.recv(32).decode())
        ivi = int.from_bytes(iv, "big")

        pt = b''
        for i in range(256 - 1):
            pt += ((ivi + i + 1) ^ ivi).to_bytes(16, byteorder="big")

        r.recvuntil('plaintext = ')
        r.sendline(pt.hex())

        r.recvuntil('tag = ')
        tag = r.recv(32).decode()
        r.recvuntil('It looks like  ')
        enc_iv_partial = r.recv(31).decode()

        r2.sendlineafter('tag = ',tag)
        r2.sendlineafter('partial enc iv = ',enc_iv_partial)
        ans = eval(r2.recvline().decode().strip())
        ans = random.choice(ans)
        r.sendline(f"{ans:x}")

        r.recvline()
        if b'Sorry,' in r.recvline():
            break
        
        if _ == 19:
            exit(0)
    
    r.close()
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2021/plaidctf-2021/leaky-block-cipher/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/plaidctf-2021/leaky-block-cipher/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
