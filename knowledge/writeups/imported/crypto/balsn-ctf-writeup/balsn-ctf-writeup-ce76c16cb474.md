# PwnThyBytes CTF 2019

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD8BD40BB2460311`
> Repository: balsn/ctf_writeup
> Original path: 20190928-pwnthybytesctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190928-pwnthybytesctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20190928 Pwnthybytesctf
**Difficulty:** 

## Description

from pwn import * from hashlib import * import hashlib host, port = '{target_ip}', 13374 p_head_ans, p_tail_ans = '', '' p_head_l, p_tail_l = [], [] def send(r): global p_head_ans, p_tail_ans, p_head_l, p_tail_l salt_1 = os.urandom(11) + '\x00' salt_2 = '\x00' + os.urandom(11) salt = salt_1 + salt_2 r.sendline(salt.encode('hex')) h = r.recvline()[:-1].decode('hex') l_pass, r_pass = h[:32], h[32:] p_head = xor(xor(l_pass[-12:], salt_1), l_pass[:12]) p_tail = xor(xor(r_pass[:12], salt_2), r_pass[-12:]) if not p_head_ans: if p_head in p_head_l: print('found p_head') print(p_head) p_head_ans = p_head else: p_head_l.append(p_head) if not p_tail_ans: if p_tail in p_tail_l: print('found p_tail')

## Concept

from pwn import * from hashlib import * import hashlib host, port = '{target_ip}', 13374 p_head_ans, p_tail_ans = '', '' p_head_l, p_tail_l = [], [] def send(r): global p_head_ans, p_tail_ans, p_head_l, p_tail_l salt_1 = os.urandom(11) + '\x00' salt_2 = '\x00' + os.urandom(11) salt = salt_1 + salt_2 r.sendline(salt.encode('hex')) h = r.recvline()[:-1].decode('hex') l_pass, r_pass = h[:32], h[32:] p_head = xor(xor(l_pass[-12:], salt_1), l_pass[:12]) p_tail = xor(xor(r_pass[:12], salt_2), r_pass[-12:]) if not p_head_ans: if p_head in p_head_l: print('found p_head') print(p_head) p_head_ans = p_head else: p_head_l.append(p_head) if not p_tail_ans: if p_tail in p_tail_l: print('found p_tail')

## Objective

Reproduce the documented solution for PwnThyBytes CTF 2019 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
## Memory Corruption

### ace of spades

x86 32bit efl, strcpy has vulnerabilty when the src and dest are overlaping.
duplicating ace of spades, make play point be 16000.

Then, overwrite the rbp and ret addr, ROP attack.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
## Crypto
### Wrong ring
Those coefficients of high degree error terms are very small(less than 0.5).
So just take those high degree terms from each result and solve some linear equations to get the flag

### Avec
The keyspace is only 32bits:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
So it is feasible to bruteforce the key.

However, we also need its nonce to decrypt our flag. To recover nonce, we need to know how GCM works.
In GCM mode, plaintext is encrypted using CTR mode, and then we calculate a hash of all ciphertext & auth data & length.
After that, we generate authentication tag by XOR the hash with first block of CTR keystream.

We can calculate the hash without nonce, so we can recover the first keystream block by xor the hash with final tag.
And the plaintext of first block is nonce.

### LOTR
The signature is 243 ciphertext of RSA, and the way they verify it is decrypting them with a public key, xor together, and check whether they are equal to the hash.
It's is not possible to forge the plaintext without secret key, but we can select which plaintext to xor.
To solve this task, I generate a pair of ciphertext randomly for each RSA key, and solve a GF2 linear equations to decide which one to use.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** If the equation has no solution, just generate another one.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190928-pwnthybytesctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190928-pwnthybytesctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
