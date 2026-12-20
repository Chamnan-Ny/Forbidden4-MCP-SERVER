# UIUCTF 2023 - Group Project [Cryptography]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9ED6A05541884CB`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/uiuctf-2023-group-project-cryptography-74248dda81a9.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/uiuctf-2023-group-project-cryptography-74248dda81a9.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for UIUCTF 2023 - Group Project [Cryptography].

## Concept

Reproduce the documented solution for UIUCTF 2023 - Group Project [Cryptography] and recover the flag.

## Objective

Reproduce the documented solution for UIUCTF 2023 - Group Project [Cryptography] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```text
from Crypto.Util.number import getPrime, long_to_bytes
from random import randint
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

with open("/flag", "rb") as f:
flag = f.read().strip()

def main():
print("[$] Did no one ever tell you to mind your own business??")

g, p = 2, getPrime(1024)
a = randint(2, p - 1)
A = pow(g, a, p)
print("[$] Public:")
print(f"[$] {g = }")
print(f"[$] {p = }")
print(f"[$] {A = }")

try:
k = int(input("[$] Choose k = "))
except:
print("[$] I said a number...")

if k == 1 or k == p - 1 or k == (p - 1) // 2:
print("[$] I'm not that dumb...")

Ak = pow(A, k, p)
b = randint(2, p - 1)
B = pow(g, b, p)
Bk = pow(B, k, p)
S = pow(Bk, a, p)

key = hashlib.md5(long_to_bytes(S)).digest()
cipher = AES.new(key, AES.MODE_ECB)
c = int.from_bytes(cipher.encrypt(pad(flag, 16)), "big")

print("[$] Ciphertext using shared 'secret' ;)")
print(f"[$] {c = }")

if __name__ == "__main__":
main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
.....snip....
key = hashlib.md5(long_to_bytes(S)).digest()
cipher = AES.new(key, AES.MODE_ECB)
c = int.from_bytes(cipher.encrypt(pad(flag, 16)), "big")

print("[$] Ciphertext using shared 'secret' ;)")
print(f"[$] {c = }")
....snip....

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
....snip....
try:
k = int(input("[$] Choose k = "))
except:
print("[$] I said a number...")

if k == 1 or k == p - 1 or k == (p - 1) // 2:
print("[$] I'm not that dumb...")

Ak = pow(A, k, p)
b = randint(2, p - 1)
B = pow(g, b, p)
Bk = pow(B, k, p)
S = pow(Bk, a, p)
....snip...

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```text
from Crypto.Util.number import *
from Crypto.Cipher import AES
from sympy import *
from pwn import *
import hashlib

io = remote("group.chal.uiuc.tf", 1337)
io.recvuntil(b"business??\n[$] Public:\n")
g = io.recvline().decode("utf-8").replace("[$] ", "").replace("\n", "")
p = io.recvline().decode("utf-8").replace("[$] ", "").replace("\n", "")
A = io.recvline().decode("utf-8").replace("[$] ", "").replace("\n", "")

# if k == 1 or k == p - 1 or k == (p - 1) // 2:
k = totient(p.split("p = ")[1])

io.sendline(str(k).encode())
io.recvuntil(b"Ciphertext using shared 'secret' ;)\n")

c = io.recvline().decode("utf-8").replace("[$] ", "").replace("\n", "")

io.close()

g = int(g.split("g = ")[1])
p = int(p.split("p = ")[1])
A = int(A.split("A = ")[1])
c = int(c.split("c = ")[1])

S = pow(A, k, p)

print(f"[+] K = {k}")
print(f"[+] S = {S}")

key = hashlib.md5(long_to_bytes(S)).digest()
print(f"[+] Key = {key}")
cipher = AES.new(key, AES.MODE_ECB)
flag = cipher.decrypt(long_to_bytes(c)).decode("utf-8")
print(f"[+] Flag = {flag}")
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/uiuctf-2023-group-project-cryptography-74248dda81a9.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/uiuctf-2023-group-project-cryptography-74248dda81a9.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
