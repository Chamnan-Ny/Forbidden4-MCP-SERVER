# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-326DB6BE0293D99F`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: GPOCS/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/GPOCS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

GPOCS is a service that generates password and allows you to test them by asking you to find which password it has generated. By rate-limiting the amount of attempts you can do, it prevents you from simply brute-forcing the passwords: you are only given 8 testing attempts over a password range of $12^2 = 144$ passwords. Since this is repeated 20 times, the probability of solving the challenge by pure luck is extremely low.

## Concept

GPOCS is a service that generates password and allows you to test them by asking you to find which password it has generated. By rate-limiting the amount of attempts you can do, it prevents you from simply brute-forcing the passwords: you are only given 8 testing attempts over a password range of $12^2 = 144$ passwords. Since this is repeated 20 times, the probability of solving the challenge by pure luck is extremely low.

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

python, pwntools

## Phases

### exploitation: Exploit

[1] Len et al. "Partitioning Oracle Attacks" (USENIX Security 2021) [2] Kryptos Logic "Faster Poly1305 Key Multicollisions" (https://www.kryptoslogic.com/blog/2021/01/faster-poly1305-key-multicollisions/)

```python
import itertools
import base64
import math
import os

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.algorithms import ChaCha20
from cryptography.hazmat.primitives.poly1305 import Poly1305
from cryptography.hazmat.primitives.ciphers import Cipher
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from pwn import *

HOST = os.environ.get("HOST", "gpocs.challs.teamitaly.eu")
PORT = int(os.environ.get("PORT", 15005))

context.log_level = 'debug'

q = 2^130-5
R = GF(q)
P. = R[]

def convert_passwords(passwords: list[str], salt: str):
    result = []
    salt = bytes.fromhex(salt)

    for password in passwords:
        k = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1).derive(password.encode())
        chacha = Cipher(ChaCha20(k, b'\x00' * 16), mode=None).encryptor()
        rs = chacha.update(b'\x00'*32)
        r = int.from_bytes(rs[:16], 'little') & 0x0ffffffc0ffffffc0ffffffc0fffffff
        s = int.from_bytes(rs[16:], 'little')
        result.append((k, r, s))
    return result

def create_ciphertext(key_list: list[tuple[bytes, bytes, bytes]]):
    k, r, s = zip(*key_list)

    l = len(k)
    d = 30

    # target common tag
    tag = randint(0, 2^128)

    # final polynomial has l+d blocks
    E = ((16 * (l+d)) ')
    return b'OK' in res

def handle_round(r):
    r.recvuntil(b'following words: \n')
    words = r.recvline().decode().strip().split()
    r.recvuntil(b'salt (hex-encoded): ')
    salt = r.recvline().decode().strip()
    r.recvuntil(b'>')
    print('[!] Using words: ', words)
    print('[!] Using salt: ', salt)

    assert len(words) == 12

    passwords = ['-'.join(ww) for ww in itertools.product(words, repeat=2)]

    # Run binary search, until one candidate is left
    while (l := len(passwords)) > 1:
        print(f'[!] Running binary search, current search space length: {l}')
        half_idx = math.ceil(l/2)
        half = passwords[:half_idx]
        ctxt = create_ciphertext(convert_passwords(half, salt))

        if submit_ciphertext(r, ctxt):
            passwords = half
        else:
            passwords = passwords[half_idx:]

    print(f'[*] Found password! {passwords[0]}')

    r.sendline(b'2')
    r.recvuntil('Send your password guess: ')
    r.sendline(passwords[0].encode())
    r.recvuntil(b'Good job!')

def main():
    r = remote(HOST, PORT)
    r.sendline(b'')

    for i in range(20):
        print(f'\n!!! ------ CURRENTLY IN ROUND {i+1} ------- !!!\n')
        handle_round(r)

    r.interactive()

if __name__ == "__main__":
    main()
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `GPOCS/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/GPOCS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
