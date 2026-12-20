# Halloween

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-006C115E89A1DB25`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Crypto/Halloween/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/Halloween/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Boo! Do you believe in ghosts ? I sure don't. Host : nc crypto.heroctf.fr 9001 Format : <REDACTED_FLAG> Author : Alol

## Concept

Boo! Do you believe in ghosts ? I sure don't. Host : nc crypto.heroctf.fr 9001 Format : <REDACTED_FLAG> Author : Alol

## Objective

Reproduce the documented solution for Halloween and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)

## Tools

netcat, python, pwntools, dig

## Phases

### analysis: Write up

The challenge prints the encrypted flag before repeatedly encrypting user-submitted data. On the surface this is not vulnerable code, the key and nonce are generated properly meaning that the keystream should be 2\*\*68 bytes long before the counter wraps around and the keystream repeats. We need to dig deeper. Looking into the source code we find this function that, supposedly, increments the counter. The screenshot below taken from one of the tickets I handled illustrates clearly what's wrong.

```py
# https://github.com/drobotun/gostcrypto/blob/master/gostcrypto/gostcipher/gost_34_13_2015.py#L841C5-L841C8
    def _inc_ctr(self, ctr: bytearray) -> bytearray:
        internal = 0
        bit = bytearray(self.block_size)
        bit[self.block_size - 1] = 0x01
        for i in range(self.block_size):
            internal = ctr[i] + bit[i] + (internal << 8)
            ctr[i] = internal & 0xff
        return ctr
```

### analysis: Write up (command 2)

The challenge prints the encrypted flag before repeatedly encrypting user-submitted data. On the surface this is not vulnerable code, the key and nonce are generated properly meaning that the keystream should be 2\*\*68 bytes long before the counter wraps around and the keystream repeats. We need to dig deeper. Looking into the source code we find this function that, supposedly, increments the counter. The screenshot below taken from one of the tickets I handled illustrates clearly what's wrong.

```py
from pwn import *

BS = 16
# io = process(["python3", "chall.py"])
io = remote("crypto.heroctf.fr", 9001)

io.recvuntil(b"It's almost Halloween, time to get sp00")
flag = bytes.fromhex(io.recvuntil(b"00ky")[:-4].decode())
io.recvline()

io.sendline(b"00" * BS * 256)
keystream = bytes.fromhex(io.recvlineS())

print(xor(flag, keystream[-(1 + len(flag) // BS) * BS :])[: len(flag)])
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Crypto/Halloween/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Crypto/Halloween/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
