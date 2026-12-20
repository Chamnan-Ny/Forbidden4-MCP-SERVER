# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13E243678806A638`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Verilicious/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Verilicious/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Verilicious ​ 4th March 2025 ​ Prepared By: rasti ​ Challenge Author(s): rasti ​ Difficulty: Medium ​ Classification: Official

## Concept

This is one of these challenges that can be solved by finding the right paper or figuring out the attack manually, which would certainly take much more time. In fact, the attack for this challenge is showcased at page 32 of this amazing paper (and resource). The key point for understanding the attack is that valid PKCS#1 v1.5 padded messages, start with the bytes \x00\x02. As mentioned, let $B = 2^{l - 16}$, where $l$ is the bit length of $n$. It holds that: $$2B \leq r_im \pmod N < 3B$$ One can verify this with local experiments for example with a 1024-bit modulus $N$: Since a message with valid padding always starts with 0002, it should lie between $2B$ and $3B$. With some rearrangement, w

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic knowledge of how RSA works.
- Familiar with the PKCS#1 v1.5 padding scheme.
- Familiar with translating linear equations into matrices and vectors.
- Basic knowledge of the Hidden Number Problem.
- Know how to research online papers for cryptographic attacks

## Tools

python, openssl, pycryptodome, sage

## Phases

### exploitation: Analyzing the source code

The source of the challenge is the following: Looking at output.txt, we see the encrypted flag in hex format and a list $R$ with 78 integers, all of them being $< N$, the public modulus. Let us go ahead and examine the source script in more detail. It looks like the meat of the challenge is inside the Verilicious class and more specifically in the verify function. First, an RSA cipher is initialized using the PKCS#1 v1.5 padding scheme. verify receives a ciphertext c, decrypts it with the privat

```python
from Crypto.Cipher import PKCS1_v1_5
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA
from Crypto.Util.number import getPrime, long_to_bytes as l2b, bytes_to_long as b2l
from random import seed, randbytes
from data import R, s

seed(s)

class Verilicious:
    def __init__(self):
        self.key = RSA.import_key(open('privkey.pem', 'rb').read())
        self.cipher = PKCS1_v1_5.new(self.key, randbytes)

    def verify(self, c):
        c = b'\x00'*(self.key.n.bit_length()//8-len(c)) + c
        return int(self.cipher.decrypt(c, sen := get_random_bytes(self.key.n.bit_length()//8)) != sen)

    def encrypt(self, m):
        return self.cipher.encrypt(m)

ver = Verilicious()

enc_flag = ver.encrypt(open('flag.txt', 'rb').read()).hex()

assert all(ver.verify(l2b(pow(r, ver.key.e, ver.key.n) * int(enc_flag, 16) % ver.key.n)) for r in R)

import os ; os.system('openssl rsa -in privkey.pem -pubout -out pubkey.pem')

with open('output.txt', 'w') as f:
    f.write(f'{enc_flag = }\n')
    f.write(f'{R = }\n')
```

**Expected:** output.

### exploitation: Analyzing the source code (command 2)

The source of the challenge is the following: Looking at output.txt, we see the encrypted flag in hex format and a list $R$ with 78 integers, all of them being $< N$, the public modulus. Let us go ahead and examine the source script in more detail. It looks like the meat of the challenge is inside the Verilicious class and more specifically in the verify function. First, an RSA cipher is initialized using the PKCS#1 v1.5 padding scheme. verify receives a ciphertext c, decrypts it with the privat

Documented artifact:
enc_flag = '723e808e262486bb05c39cef2a4ca2334e885ce90ebf318d6f0ab1d9e95fc9650cf95e7e4d5df2e3afef8aba4796240e958be4cc933cb944a0ec748619cdb9138b11ad0eb2e5f492c6280909e55def3db966cc96eb02f0212be4b33c04f5b4576d2d87a180649b6770dac45fd07d17d0a68bbbed87c0d18cd1610c1d52c25b52'
R = [134115821619995314496122564547916126947599980819405235082517192808507030501092656706168887309982033289987953471348763955476089416556147406160259955040757648917395767651179830169779066153799931136707924690852827516288300826437643041264226686893395744277118552895070277286649305077822610943759606681582403285622, ...,
130829797409030268973352996767957779365311690002579378946982172341323743450377476516069574855855224485237210467599418067612712824380628946412878127911436900313997947604882192929110839317179000399541063224855604445875473626055054487308281408204582792705082064340692302772564869303002107776645416860156072622955]

**Expected:** output.

### analysis: Finding the vulnerability

This is one of these challenges that can be solved by finding the right paper or figuring out the attack manually, which would certainly take much more time. In fact, the attack for this challenge is showcased at page 32 of this amazing paper (and resource). The key point for understanding the attack is that valid PKCS#1 v1.5 padded messages, start with the bytes \x00\x02. As mentioned, let $B = 2^{l - 16}$, where $l$ is the bit length of $n$. It holds that: $$2B \leq r_im \pmod N < 3B$$ One can

```python
>>> p = getPrime(512)
>>> q = getPrime(512)
>>> n = p*q
>>> B = 2**(n.bit_length()-16)
>>> B.to_bytes(n.bit_length()//8).hex()
'0001000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
>>> (2*B).to_bytes(n.bit_length()//8).hex()
'0002000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
>>> (3*B).to_bytes(n.bit_length()//8).hex()
'0003000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000'
```

**Expected:** showcased at page 32 of this amazing paper (and resource).

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Verilicious/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Verilicious/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
