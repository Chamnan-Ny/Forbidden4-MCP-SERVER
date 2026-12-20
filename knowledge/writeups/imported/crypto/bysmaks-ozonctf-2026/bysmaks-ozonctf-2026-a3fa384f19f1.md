# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABCCC7521E8C34F7`
> Repository: bysmaks/OzonCTF-2026
> Original path: crypto/sign/solve/solve.py
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/crypto/sign/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

context.log_level = "debug" # pi = process("sign/target/release/sign")

## Concept

context.log_level = "debug" # pi = process("sign/target/release/sign")

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto

## Tools

pwntools, sage

## Phases

### analysis: Review the documented script

context.log_level = "debug" # pi = process("sign/target/release/sign")

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from sage.all import *
from pwn import *
import re
import ast

# context.log_level = "debug"
context.encoding = "ASCII"

E = 0x10001

msg = int.from_bytes(
    b"Help Gosha fix his spacecraft and give him moneys!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!",
    "little",
)

while True:
    # pi = process("sign/target/release/sign")
    pi = remote("localhost", 6971)
    pi.recvuntil("Public key: ")
    N = int(pi.recvline())
    r = pow(msg, E, N)
    bts = r.to_bytes((r.bit_length() + 7) // 8, "little")
    if ord("\n") not in bts:
        break
    pi.close()
    print("retrying")

pi.sendlineafter(
    "Enter assignment to encrypt: ",
    bts,
)

pi.recvuntil("Encrypted assignment: ")
m = re.search(
    r"Ciphertext { iv: (\[[^]]+\]), ct: (\[[^]]+\]), tag: ([0-9]+) }",
    pi.recvline().decode(),
)
# iv = bytes(ast.literal_eval(m.group(1)))
ct = bytes(ast.literal_eval(m.group(2)))
tag = ast.literal_eval(m.group(3))

semi_poly1305 = 0
for i in range(0, len(ct), 16):
    chunk = ct[i : i + 16] + bytes([1])
    c = int.from_bytes(chunk, "little")
    semi_poly1305 = (semi_poly1305 + c) * msg % N

s = tag - semi_poly1305

bts = msg.to_bytes((msg.bit_length() + 7) // 8, "little")
assert ord("\n") not in bts
pi.sendlineafter(
    "Enter assignment to encrypt: ",
    bts,
)

pi.recvuntil("Encrypted assignment: ")
m = re.search(
    r"Ciphertext { iv: (\[[^]]+\]), ct: (\[[^]]+\]), tag: ([0-9]+) }",
    pi.recvline().decode(),
)
# iv = bytes(ast.literal_eval(m.group(1)))
ct = bytes(ast.literal_eval(m.group(2)))
tag = ast.literal_eval(m.group(3))

PR = PolynomialRing(Zmod(N), "x")
x = PR.gen()

tag_poly = 0
for i in range(0, len(ct), 16):
    chunk = ct[i : i + 16] + bytes([1])
    c = int.from_bytes(chunk, "little")
    tag_poly = (tag_poly + c) * x
tag_poly += s
tag_poly -= tag

def poly_gcd(p, q):
    if p == q:
        return p
    if p == 0:
        return q
    if q == 0:
        return p
    if p > q:
        return poly_gcd(p % q, q)
    else:
        return poly_gcd(p, q % p)

signature_poly = x**E - msg

g = poly_gcd(tag_poly, signature_poly)

a, b = g.coefficients()
sig = -a / b

pi.sendlineafter("Enter the signature:", str(sig))
print(pi.recvline())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `crypto/sign/solve/solve.py`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/crypto/sign/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
