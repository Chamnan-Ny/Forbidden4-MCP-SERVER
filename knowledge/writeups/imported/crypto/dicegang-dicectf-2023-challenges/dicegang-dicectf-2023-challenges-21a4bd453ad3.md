# provably secure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2D64C49B4F8C7B1`
> Repository: DiceGang/dicectf-2023-challenges
> Original path: crypto/provably-secure/solve.py
> Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/crypto/provably-secure/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Dicectf 2023 Challenges
**Difficulty:** 

## Description

Solves one iteration, requires manually inputting stuff

## Concept

Solves one iteration, requires manually inputting stuff

## Objective

Use the documented provably secure 2 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- provably secure
- crypto
- provably secure 2

## Tools

pycryptodome

## Phases

### analysis: Review the documented script

Solves one iteration, requires manually inputting stuff

**Expected:** The script's inputs and assumptions match the target.

### exploitation: provably secure

Run the documented provably secure script with challenge-specific values.

```python
# Solves one iteration, requires manually inputting stuff
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Util.strxor import strxor

n0 = int(input("pk0: "))
n1 = int(input("pk1: "))

pk0 = PKCS1_OAEP.new(RSA.construct((n0, 65537)), hashAlgo=SHA256)
pk1 = PKCS1_OAEP.new(RSA.construct((n1, 65537)), hashAlgo=SHA256)

ct = bytes.fromhex(input("ct: ").strip())
ct0 = ct[:256]
ct1 = ct[256:]

print("Decrypt for r: ", ct0.hex() + pk1.encrypt(b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00').hex())

print("Decrypt for r': ", pk0.encrypt(b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00').hex() + ct1.hex())

r = bytes.fromhex(input("r: ").strip())
r_prime = bytes.fromhex(input("r': ").strip())

print("msg: ", strxor(r, r_prime).hex())
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: provably secure 2

Run the documented provably secure 2 script with challenge-specific values.

```python
# Solves one iteration, requires manually inputting stuff
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256
from Crypto.Util.strxor import strxor

n0 = int(input("pk0: "))
n1 = int(input("pk1: "))

pk0 = PKCS1_OAEP.new(RSA.construct((n0, 65537)), hashAlgo=SHA256)
pk1 = PKCS1_OAEP.new(RSA.construct((n1, 65537)), hashAlgo=SHA256)

ct = bytes.fromhex(input("ct: ").strip())
ct0 = ct[:256]
ct1 = ct[256:]

print("Decrypt for r: ", ct0.hex() + pk1.encrypt(b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00').hex())

print("Decrypt for r': ", pk0.encrypt(b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00').hex() + ct1.hex())

r = bytes.fromhex(input("r: ").strip())
r_prime = bytes.fromhex(input("r': ").strip())

print("msg: ", strxor(r, r_prime).hex())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2023-challenges`
- Path: `crypto/provably-secure/solve.py`
- Commit: `938afcc0a09a2bebedd5d1c18d13b363ff1d54c7`
- URL: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/crypto/provably-secure/solve.py
- Source: https://github.com/DiceGang/dicectf-2023-challenges/blob/938afcc0a09a2bebedd5d1c18d13b363ff1d54c7/crypto/provably-secure-2/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
