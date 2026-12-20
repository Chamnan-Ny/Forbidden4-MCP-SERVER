# challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-236129143FB36312`
> Repository: ImaginaryCTF/ImaginaryCTF-2023-Challenges
> Original path: Crypto/signer/challenge/solve.py
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/signer/challenge/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2023 Challenges
**Difficulty:** 

## Description

conn = process(["python3", "main.py"]) ./crchack dummy 3 | xxd ./crchack dummy 0x4662352f | xxd

## Concept

conn = process(["python3", "main.py"]) ./crchack dummy 3 | xxd ./crchack dummy 0x4662352f | xxd

## Objective

Use the documented challenge script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- challenge
- crypto
- Python

## Tools

python, pwntools

## Phases

### analysis: Review the documented script

conn = process(["python3", "main.py"]) ./crchack dummy 3 | xxd ./crchack dummy 0x4662352f | xxd

**Expected:** The script's inputs and assumptions match the target.

### exploitation: challenge

Run the documented challenge script with challenge-specific values.

```python
from pwn import *
from binascii import crc32
import os

#conn = process(["python3", "main.py"])
conn = remote("{target_ip}", 1337)

conn.recvuntil(b"n = ")
n = int(conn.recvuntil(b"-").replace(b"\n", b"")[:-1])
target = crc32(b"give me the flag!!!")

t1 = target // 3
t2 = 3

# ./crchack dummy 3 | xxd
c1 = b'aaa2u<+'
# ./crchack dummy 0x4662352f | xxd
c2 = bytes.fromhex('6161 6161 6161 6161 6161 3344 470d')

conn.sendline(b'1')
conn.sendline(c1)
conn.recvuntil(b'Signature: ')
s1 = int(conn.recvline())

conn.sendline(b'1')
conn.sendline(c2)
conn.recvuntil(b'Signature: ')
s2 = int(conn.recvline())

conn.sendline(b'2')
conn.sendline(str((s1*s2)%n).encode())

conn.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2023-Challenges`
- Path: `Crypto/signer/challenge/solve.py`
- Commit: `4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2023-Challenges/blob/4a1b779026c3b69a71bef1c8c29eb2e9f8dbee7e/Crypto/signer/challenge/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
