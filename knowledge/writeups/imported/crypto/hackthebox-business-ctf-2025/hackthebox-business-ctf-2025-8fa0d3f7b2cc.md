# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0984E365165CBE64`
> Repository: hackthebox/business-ctf-2025
> Original path: crypto/Hidden Handshake/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Hidden%20Handshake/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Hidden Handshake ​ 2th May 2025 ​ Prepared By: rasti ​ Challenge Author(s): magicfrank ​ Difficulty: Easy

## Concept

One could think to just guess the secret key, but to do that we would need to brute-force the server_secret. This is not feasible as to brute-force the 8-character password we would need to try $37^8$ combinations, which is around $2^{42}$. Looking carefully at the code we notice that pass2 is used not only for the key-derivation, but also as the nonce. This means that we can send multiple times the same pass2 and AES-CTR will reuse the same keystream. As the encryption now becomes a simple XOR with a constant unknown KEYSTREAM, if we know the plaintext we can extract the keystream and decrypt anything. Unfortunately we don't know the full plaintext, but we can control the user input. Still,

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding of AES in CTR mode and its vulnerabilities
- Familiarity with keystream recovery through chosen plaintext attacks

## Tools

python, pwntools, file

## Phases

### exploitation: Exploitation

First we connect to the challenge with pwntools Then we trigger an encryption with a long username (aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa), and with the nonce set to CONSTANT. Now we can extract the keystream by XORing the ciphertext with the plaintext. Here we don't know the full plaintext, but we know that the first part is Agent ..., your clearance for Operation Blackout is: , so we can just XOR the ciphertext with this known part, recovering the first

```python
from pwn import emote, xor

r = remote('0.0.0.0', 1337)
```

### exploitation: Exploitation (command 2)

First we connect to the challenge with pwntools Then we trigger an encryption with a long username (aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa), and with the nonce set to CONSTANT. Now we can extract the keystream by XORing the ciphertext with the plaintext. Here we don't know the full plaintext, but we know that the first part is Agent ..., your clearance for Operation Blackout is: , so we can just XOR the ciphertext with this known part, recovering the first

```py
my_nonce = b'CONSTANT'
r.sendline(my_nonce)
r.sendline(b'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa')
r.recvuntil(b'Encrypted transmission: ')
ciphertext = bytes.fromhex(r.recvline().strip().decode())
```

### exploitation: Exploitation (command 3)

First we connect to the challenge with pwntools Then we trigger an encryption with a long username (aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa), and with the nonce set to CONSTANT. Now we can extract the keystream by XORing the ciphertext with the plaintext. Here we don't know the full plaintext, but we know that the first part is Agent ..., your clearance for Operation Blackout is: , so we can just XOR the ciphertext with this known part, recovering the first

```py
plaintext = b"Agent aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, your clearance for Operation Blackout is: "
keystream = xor(ciphertext, plaintext)
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `crypto/Hidden Handshake/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/crypto/Hidden%20Handshake/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
