# EKOPARTY CTF 2015: XOR Crypter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49EF11FCE80EED17`
> Repository: ctfs/write-ups-2015
> Original path: ekoparty-ctf-2015/crypto/cry200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-ctf-2015/crypto/cry200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Ekoparty CTF 2015
**Difficulty:** 

## Description

by elliptic-shiho Summary: Breaking XOR(-Right)-Shift The "cryptor" is using XOR(-Right)-Shift. XOR(-Right)-Shift is here. this is very weak, and decrypt function is here: so, I wrote this code to solve: flag is <REDACTED_FLAG> written by @elliptic_shiho

## Concept

by elliptic-shiho Summary: Breaking XOR(-Right)-Shift The "cryptor" is using XOR(-Right)-Shift. XOR(-Right)-Shift is here. this is very weak, and decrypt function is here: so, I wrote this code to solve: flag is <REDACTED_FLAG> written by @elliptic_shiho

## Objective

Reproduce the documented solution for EKOPARTY CTF 2015: XOR Crypter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by elliptic-shiho Summary: Breaking XOR(-Right)-Shift The "cryptor" is using XOR(-Right)-Shift. XOR(-Right)-Shift is here. this is very weak, and decrypt function is here: so, I wrote this code to solve: flag is <REDACTED_FLAG> written by @elliptic_shiho

Documented artifact:
y = enc(x) = x ^ (x >> 16)

### analysis: Write-up (command 2)

by elliptic-shiho Summary: Breaking XOR(-Right)-Shift The "cryptor" is using XOR(-Right)-Shift. XOR(-Right)-Shift is here. this is very weak, and decrypt function is here: so, I wrote this code to solve: flag is <REDACTED_FLAG> written by @elliptic_shiho

Documented artifact:
dec(y) {
  x = y & (0b11111111111111111 > 16)) & (0b111111111111111)
  return x
}

### analysis: Write-up (command 3)

by elliptic-shiho Summary: Breaking XOR(-Right)-Shift The "cryptor" is using XOR(-Right)-Shift. XOR(-Right)-Shift is here. this is very weak, and decrypt function is here: so, I wrote this code to solve: flag is <REDACTED_FLAG> written by @elliptic_shiho

```python
import struct

# cipher text
ct = "CjBPewYGc2gdD3RpMRNfdDcQX3UGGmhpBxZhYhFlfQA=".decode("base64")

# decompose into 4 bytes.(and unpack)
c = []
while len(ct) > 0:
  c += [struct.unpack("I", ct[:4])[0]]
  ct = ct[4:]

# xor-(right)-shift decryptor
def dec_xorshift(x, b=16):
  res = x & (0b11111111111111111 > b)) & (0b111111111111111);
  return res

s = ""
for x in c:
  s += hex(dec_xorshift(x))[2:].replace("L", "").decode("hex")[::-1]
print s
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ekoparty-ctf-2015/crypto/cry200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-ctf-2015/crypto/cry200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
