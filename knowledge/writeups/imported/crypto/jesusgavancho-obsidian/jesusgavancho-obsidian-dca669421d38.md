# crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-497D4427F08F8418`
> Repository: jesusgavancho/obsidian
> Original path: notes/crypto.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/notes/crypto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Crypton: https://github.com/ashutosh1206/Crypton Cryptohack: https://cryptohack.org/ Cryptopals: https://cryptopals.com/

## Concept

Crypton: https://github.com/ashutosh1206/Crypton Cryptohack: https://cryptohack.org/ Cryptopals: https://cryptopals.com/

## Objective

Reproduce the documented solution for crypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AES
- Crypto Crash Course
- Crypto Crash Course (command 2)

## Tools

python, cyberchef, dcode, pycryptodome

## Phases

### analysis: AES

Use this tool to decrypt AES encrypted files: http://aes.online-domain-tools.com/ Or use python

```text
from Crypto.Cipher import AES

obj = AES.new('This is a key123', AES.MODE_CBC, 'This is an IV456')
message = "The answer is no"
ciphertext = obj.encrypt(message)
'\xd6\x83\x8dd!VT\x92\xaa`A\x05\xe0\x9b\x8b\xf1'

obj2 = AES.new('This is a key123', AES.MODE_CBC, 'This is an IV456')
obj2.decrypt(ciphertext)
'The answer is no'
```

### analysis: Crypto Crash Course

XOR has a property that makes it important for crypto: So we can produce a cryptographic scheme as follows: 1. Generate a Key of N random bits 2. Plaintext ^ Key = Ciphertext 3. Ciphertext ^ Key = Plaintext This is called one-time pad (OTP) and it has its limitations. Types of Ciphers: 1. Symmetric: both sides share the same key 1. Stream: data encrypted byte-wise 2. Block: data encrypted block-wise 2. Asymmetric: both sides has pair of keys Stream Ciphers: RC4: used in SSL. Operation similar to

Documented artifact:
If   D = A^B
Then A = D^B
And  B = D^A

**Expected:** output.

### analysis: Crypto Crash Course (command 2)

XOR has a property that makes it important for crypto: So we can produce a cryptographic scheme as follows: 1. Generate a Key of N random bits 2. Plaintext ^ Key = Ciphertext 3. Ciphertext ^ Key = Plaintext This is called one-time pad (OTP) and it has its limitations. Types of Ciphers: 1. Symmetric: both sides share the same key 1. Stream: data encrypted byte-wise 2. Block: data encrypted block-wise 2. Asymmetric: both sides has pair of keys Stream Ciphers: RC4: used in SSL. Operation similar to

Documented artifact:
A ^ C = A'
B ^ C = B'

A' ^ B' = (A^C) ^ (B^C)
A' ^ B' = A ^ B

# Thus, if we have encrypted text B'
# We can generate A and A' to get B

**Expected:** output.

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `notes/crypto.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/notes/crypto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
