# beginners rsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62FB72028BA6D712`
> Repository: kossiitkgp/ctf-writeups
> Original path: WaniCTF_2024/crypto/beginners_rsa/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/crypto/beginners_rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** WaniCTF 2024
**Difficulty:** 

## Description

We are given the encryption source code chall.py and the message to decode output.txt First we had to learn what RSA is. RSA is a cipher named after its creators. One of problems in cryptogrphy is the necessity of having to share the key with someone so that they can decrypt your message. Public key ciphers like RSA can be encrypted by anyone, but decrypted only by those with the private key, so it is no longer a *necessity* for the encrypter to have to share a key with the receiver. The way typical RSA works is that two very large and random prime numbers are generated these are our $p$ and $q$ we can work with PyCrypto library which can be installed on Arch with using $p$ and $q$ as our pr

## Concept

We are given the encryption source code chall.py and the message to decode output.txt First we had to learn what RSA is. RSA is a cipher named after its creators. One of problems in cryptogrphy is the necessity of having to share the key with someone so that they can decrypt your message. Public key ciphers like RSA can be encrypted by anyone, but decrypted only by those with the private key, so it is no longer a *necessity* for the encrypter to have to share a key with the receiver. The way typical RSA works is that two very large and random prime numbers are generated these are our $p$ and $q$ we can work with PyCrypto library which can be installed on Arch with using $p$ and $q$ as our pr

## Objective

Reproduce the documented solution for beginners rsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)
- Approach (command 3)

## Tools

python, dcode, pycryptodome

## Phases

### analysis: Approach

We are given the encryption source code chall.py and the message to decode output.txt First we had to learn what RSA is. RSA is a cipher named after its creators. One of problems in cryptogrphy is the necessity of having to share the key with someone so that they can decrypt your message. Public key ciphers like RSA can be encrypted by anyone, but decrypted only by those with the private key, so it is no longer a *necessity* for the encrypter to have to share a key with the receiver. The way typ

```text
from Crypto.Util.number import *

p = getPrime(1024)
q = getPrime(1024)
```

**Expected:** sudo pacman -S python-pycrptodome

### analysis: Approach (command 2)

We are given the encryption source code chall.py and the message to decode output.txt First we had to learn what RSA is. RSA is a cipher named after its creators. One of problems in cryptogrphy is the necessity of having to share the key with someone so that they can decrypt your message. Public key ciphers like RSA can be encrypted by anyone, but decrypted only by those with the private key, so it is no longer a *necessity* for the encrypter to have to share a key with the receiver. The way typ

Documented artifact:
n = p*q

**Expected:** sudo pacman -S python-pycrptodome

### analysis: Approach (command 3)

We are given the encryption source code chall.py and the message to decode output.txt First we had to learn what RSA is. RSA is a cipher named after its creators. One of problems in cryptogrphy is the necessity of having to share the key with someone so that they can decrypt your message. Public key ciphers like RSA can be encrypted by anyone, but decrypted only by those with the private key, so it is no longer a *necessity* for the encrypter to have to share a key with the receiver. The way typ

Documented artifact:
e = 0x10001 # 65537

**Expected:** sudo pacman -S python-pycrptodome

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `WaniCTF_2024/crypto/beginners_rsa/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/crypto/beginners_rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
