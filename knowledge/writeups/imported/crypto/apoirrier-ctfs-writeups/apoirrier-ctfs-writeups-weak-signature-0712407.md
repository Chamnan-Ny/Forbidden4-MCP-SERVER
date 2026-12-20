# Weak Signature

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-806FBB5DDFA61474`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Crypto/WeakSignature.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/WeakSignature.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Comme décrit dans la notice d'utilisation, la signature ne dépend que de la somme de contrôle calculée à partir du fichier et non du fichier lui-même. Ainsi, on peut chercher une collision entre le fichier fourni déjà signé, et un fichier Python qu'on souhaite exécuter. Ils auront alors la même signature. La fonction pour calculer la somme de contrôle est la suivante: Un moyen de trouver une collision est donc d'avoir un fichier de même taille dont la somme est identique.

## Concept

Reproduce the documented solution for Weak Signature and recover the flag.

## Objective

Reproduce the documented solution for Weak Signature and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pwntools, file

## Phases

### exploitation: Solution

First, we extract from the given signed file the Python script and its signature: We get the target checksum: it can be factorized as 2*7*61*1447. My goal is to find a script of size 2*61 where the sum of its bytes is 7*1447. To do so, I create a Python script printing the flag, then I add a comment and I will fill this comment with bytes so the length and sum will produce the correct checksum. Once this is done, we can send the script: Flag:

```python
from sign import checksum

with open("script.py.zsig", "rb") as f:
    magic = f.read(5)
    if magic != b"\x01ZSig":
        print("Error")
    
    f.read(1)
    signature_bytes = f.read(300)
    signature = int.from_bytes(signature_bytes, "big")

    f.read(1)
    size = int.from_bytes(f.read(4), "big")

    f.read(1)
    data = f.read()

    if len(data) != size:
        print("Error")

target = checksum(data)
```

### exploitation: Solution (command 2)

First, we extract from the given signed file the Python script and its signature: We get the target checksum: it can be factorized as 2*7*61*1447. My goal is to find a script of size 2*61 where the sum of its bytes is 7*1447. To do so, I create a Python script printing the flag, then I add a comment and I will fill this comment with bytes so the length and sum will produce the correct checksum. Once this is done, we can send the script: Flag:

```python
myscript = """
print(open("flag.txt").read()) # """.encode()

target_len = 2*61
target_sum = 7*1447
assert(target_len * target_sum == target)

for i in range(target_len-len(myscript)):
    filler = (target_sum - sum(myscript)) // (target_len-len(myscript))
    myscript += chr(filler).encode()

assert(checksum(myscript) == target)
```

### exploitation: Solution (command 3)

First, we extract from the given signed file the Python script and its signature: We get the target checksum: it can be factorized as 2*7*61*1447. My goal is to find a script of size 2*61 where the sum of its bytes is 7*1447. To do so, I create a Python script printing the flag, then I add a comment and I will fill this comment with bytes so the length and sum will produce the correct checksum. Once this is done, we can send the script: Flag:

```python
from base64 import b64encode
from pwn import *

size_bytes = len(myscript).to_bytes(4, "big")
out_bytes = b"\x01ZSig\x02" + signature_bytes + b"\x03" + size_bytes + b"\x04" + myscript
out64 = b64encode(out_bytes)

sh = remote("challenge.404ctf.fr", 32441)
sh.recvline()
sh.sendline(out64)
sh.interactive()
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Crypto/WeakSignature.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Crypto/WeakSignature.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
