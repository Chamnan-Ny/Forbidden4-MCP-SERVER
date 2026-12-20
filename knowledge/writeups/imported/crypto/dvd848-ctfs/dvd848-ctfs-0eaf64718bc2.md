# Extremely Covert Bytes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3360388E376454D`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Extremely_Covert_Bytes.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Extremely_Covert_Bytes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

DuckyDebugDuck is taking Computer Security this semester and he decided to create this encryption service using an encryption he seen in class, and again he hid a flag in it, see if you can get it.

## Concept

DuckyDebugDuck is taking Computer Security this semester and he decided to create this encryption service using an encryption he seen in class, and again he hid a flag in it, see if you can get it.

## Objective

Reproduce the documented solution for Extremely Covert Bytes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

Let's connect to the attached service: So this service allows us to enter a string and have it encrypted. The challenge title hints that the encryption algorithm is ECB: The simplest of the encryption modes is the electronic codebook (ECB) mode (named after conventional physical codebooks). The message is divided into blocks, and each block is encrypted separately. The disadvantage of this method is a lack of diffusion. Because ECB encrypts identical plaintext blocks into identical ciphertext bl

```bash
root@kali:/media/sf_CTFs/technion/Extremely_Covert_Bytes# nc ctf.cs.technion.ac.il 4013

______            _         ______     _                ______            _
|  _  \          | |        |  _  \   | |               |  _  \          | |
| | | |_   _  ___| | ___   _| | | |___| |__  _   _  __ _| | | |_   _  ___| | __
| | | | | | |/ __| |/ / | | | | | / _ \ '_ \| | | |/ _` | | | | | | |/ __| |/ /
| |/ /| |_| | (__|   <| |_| | |/ /  __/ |_) | |_| | (_| | |/ /| |_| | (__|   <
|___/  \__,_|\___|_|\_\\__, |___/ \___|_.__/ \__,_|\__, |___/  \__,_|\___|_|\_\
                        __/ |                       __/ |
                       |___/                       |___/

Enter the message you want to encrypt:
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
0b7103a86e5875c79f8b4acd56eb6eb00b7103a86e5875c79f8b4acd56eb6eb0236ea490346bb193105bc0d7c08516e266a2b8cf0c236433671ff3c1948934d6
Enter the message you want to encrypt:
```

**Expected:** root@kali:/media/sf_CTFs/technion/Extremely_Covert_Bytes# nc ctf.cs.technion.ac.il 4013

______            _         ______     _                ______            _
|  _  \          | |        |  _  \   | |               |  _  \          | |
| | | |_   _  ___| | ___   _| | | |___| |__  _   _  __ _| | | |_   _  ___| | __
| | | | | | |/ __| |/ / | | | | | / _ \ '_ \| | | |/ _` | | | | | | |/ __| |/ /
| |/ /| |_| | (__|    test
f08e51ae8bff6986a3e3ad94c1e8efa7de53d1dd8325ce35fedcb2278090cd67
...
Enter the message you want to encrypt:
>
236ea490346bb193105bc0d7c08516e266a2b8cf0c236433671ff3c1948934d6
...
Enter the message you want to encrypt:
> aaaaaaaaaaaaaaa
85be86bb45ee1adad329b1e0211e0dbd6f8e2ff1846a86c415fff222aba36dcf2433cbd5ad330b0537dfe01585021f53
...
85 be 86 bb 45 ee 1a da d3 29 b1 e0 21 1e 0d bd
a  a  a  a  a  a  a  a  a  a  a  a  a  a  a  c 
|------------------ block #0 ---------------

### exploitation: Solution (command 2)

Let's connect to the attached service: So this service allows us to enter a string and have it encrypted. The challenge title hints that the encryption algorithm is ECB: The simplest of the encryption modes is the electronic codebook (ECB) mode (named after conventional physical codebooks). The message is divided into blocks, and each block is encrypted separately. The disadvantage of this method is a lack of diffusion. Because ECB encrypts identical plaintext blocks into identical ciphertext bl

Documented artifact:
<REDACTED_FLAG>PP
|-- block #0 --||-- block #1 --||-- block #2 --|

**Expected:** root@kali:/media/sf_CTFs/technion/Extremely_Covert_Bytes# nc ctf.cs.technion.ac.il 4013

______            _         ______     _                ______            _
|  _  \          | |        |  _  \   | |               |  _  \          | |
| | | |_   _  ___| | ___   _| | | |___| |__  _   _  __ _| | | |_   _  ___| | __
| | | | | | |/ __| |/ / | | | | | / _ \ '_ \| | | |/ _` | | | | | | |/ __| |/ /
| |/ /| |_| | (__|    test
f08e51ae8bff6986a3e3ad94c1e8efa7de53d1dd8325ce35fedcb2278090cd67
...
Enter the message you want to encrypt:
>
236ea490346bb193105bc0d7c08516e266a2b8cf0c236433671ff3c1948934d6
...
Enter the message you want to encrypt:
> aaaaaaaaaaaaaaa
85be86bb45ee1adad329b1e0211e0dbd6f8e2ff1846a86c415fff222aba36dcf2433cbd5ad330b0537dfe01585021f53
...
85 be 86 bb 45 ee 1a da d3 29 b1 e0 21 1e 0d bd
a  a  a  a  a  a  a  a  a  a  a  a  a  a  a  c 
|------------------ block #0 ---------------

### exploitation: Solution (command 3)

Let's connect to the attached service: So this service allows us to enter a string and have it encrypted. The challenge title hints that the encryption algorithm is ECB: The simplest of the encryption modes is the electronic codebook (ECB) mode (named after conventional physical codebooks). The message is divided into blocks, and each block is encrypted separately. The disadvantage of this method is a lack of diffusion. Because ECB encrypts identical plaintext blocks into identical ciphertext bl

```python
# technion.py
from pwn import *

r = remote("ctf.cs.technion.ac.il", 4013)

def encrypt(text):
    r.sendlineafter("> ", text)
    return r.recvline(keepends=False).decode("ascii")
```

**Expected:** root@kali:/media/sf_CTFs/technion/Extremely_Covert_Bytes# nc ctf.cs.technion.ac.il 4013

______            _         ______     _                ______            _
|  _  \          | |        |  _  \   | |               |  _  \          | |
| | | |_   _  ___| | ___   _| | | |___| |__  _   _  __ _| | | |_   _  ___| | __
| | | | | | |/ __| |/ / | | | | | / _ \ '_ \| | | |/ _` | | | | | | |/ __| |/ /
| |/ /| |_| | (__|    test
f08e51ae8bff6986a3e3ad94c1e8efa7de53d1dd8325ce35fedcb2278090cd67
...
Enter the message you want to encrypt:
>
236ea490346bb193105bc0d7c08516e266a2b8cf0c236433671ff3c1948934d6
...
Enter the message you want to encrypt:
> aaaaaaaaaaaaaaa
85be86bb45ee1adad329b1e0211e0dbd6f8e2ff1846a86c415fff222aba36dcf2433cbd5ad330b0537dfe01585021f53
...
85 be 86 bb 45 ee 1a da d3 29 b1 e0 21 1e 0d bd
a  a  a  a  a  a  a  a  a  a  a  a  a  a  a  c 
|------------------ block #0 ---------------

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Extremely_Covert_Bytes.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Extremely_Covert_Bytes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
