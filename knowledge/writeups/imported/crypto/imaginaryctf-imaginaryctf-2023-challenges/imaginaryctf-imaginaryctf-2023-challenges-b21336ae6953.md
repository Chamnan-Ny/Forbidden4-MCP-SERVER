# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0708F0DCFF3A226`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/elliptic/challenge/solve.py
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/elliptic/challenge/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

conn = elf.process() context.log_level = 'debug' gdb.attach(conn)

## Concept

conn = elf.process() context.log_level = 'debug' gdb.attach(conn)

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- crypto

## Tools

pwntools, gdb, pycryptodome, sage

## Phases

### analysis: Review the documented script

conn = elf.process() context.log_level = 'debug' gdb.attach(conn)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
from Crypto.Util.number import long_to_bytes, bytes_to_long
from sage.all import matrix, QQ
from hashlib import sha1
from pwn import *
import random
import string
import ecdsa

context.binary = elf = ELF("./elliptic")
#conn = elf.process()
conn = remote("{target_ip}", 1337)
#context.log_level = 'debug'
#gdb.attach(conn)

def random_string():
  return bytes([ord(random.choice(string.ascii_letters)) for n in range(20)])

def convert_number_in(h): # account for little endian signatures
  return bytes_to_long(bytes.fromhex(h)[::-1])

def convert_number_out(n): # account for little endian signatures
  n = hex(n)[2:]
  if len(n) % 2 == 1:
    n = '0' + n
  return bytes.fromhex(n)[::-1].hex().upper().encode()

def shash(s):
  return bytes_to_long(sha1(s).digest()[:16][::-1])

def get_signature():
  conn.sendlineafter(b">", b"1")
  conn.sendlineafter(b":\n", b"asdf")
  conn.recvuntil(b"r = ")
  r = convert_number_in(conn.recvline().strip().decode())
  conn.recvuntil(b"s = ")
  s = convert_number_in(conn.recvline().strip().decode())
  return r, s

def get_corrupted_signature(r, s):
  msg = random_string()
  conn.sendlineafter(b">", b"2")
  # make a valid signature using (r,-s)
  conn.sendlineafter(b"r = ", convert_number_out(r))
  conn.sendlineafter(b"s = ", convert_number_out(ecdsa.SECP128r1.order-s))
  conn.sendlineafter(b":\n", b"asdf")
  conn.sendlineafter(b":\n", msg)
  conn.recvuntil(b"r = ")
  cr = convert_number_in(conn.recvline().strip().decode())
  conn.recvuntil(b"s = ")
  cs = convert_number_in(conn.recvline().strip().decode())
  return cr, cs, msg

def ecdsa_sign(val, secret_exponent):
  curve = ecdsa.SECP128r1
  n = curve.order
  G = curve.generator
  k = 1337 # lol
  p1 = k * G
  r = p1.x()
  if r == 0: raise RuntimeError("amazingly unlucky random number r")
  s = ( ecdsa.numbertheory.inverse_mod( k, n ) * ( val + ( secret_exponent * r ) % n ) ) % n
  if s == 0: raise RuntimeError("amazingly unlucky random number s")
  return r, s

def recover_sk(hashes, sigs):
  q = ecdsa.SECP128r1.order # curve order (secp128r1 parameter)
  X = 1 ', b'3')
conn.recvuntil(b"magic = ")
magic = convert_number_in(conn.recvline().strip().decode())
r, s = ecdsa_sign(magic, secret)
conn.sendlineafter(b"r = ", convert_number_out(r))
conn.sendlineafter(b"s = ", convert_number_out(s))

conn.stream()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/elliptic/challenge/solve.py`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/elliptic/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
