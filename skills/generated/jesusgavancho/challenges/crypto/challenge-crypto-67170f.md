---
id: challenge-crypto-67170f
name: crypto
description: Crypton: https://github.com/ashutosh1206/Crypton Cryptohack: https://cryptohack.org/ Cryptopals: https://cryptopals.com/
category: crypto
triggers: [crypto, rsa, unknown]
tools: [python, cyberchef, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-dca669421d38
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# crypto

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-dca669421d38.json` (`TECH-497D4427F08F8418`)
**Source validation:** `imported`

## When to use

- crypto
- rsa
- Unknown

## Steps

### 1. AES

Use this tool to decrypt AES encrypted files: http://aes.online-domain-tools.com/ Or use python

```bash
from Crypto.Cipher import AES

obj = AES.new('This is a key123', AES.MODE_CBC, 'This is an IV456')
message = "The answer is no"
ciphertext = obj.encrypt(message)
'\xd6\x83\x8dd!VT\x92\xaa`A\x05\xe0\x9b\x8b\xf1'

obj2 = AES.new('This is a key123', AES.MODE_CBC, 'This is an IV456')
obj2.decrypt(ciphertext)
'The answer is no'
```

### 2. Crypto Crash Course

XOR has a property that makes it important for crypto: So we can produce a cryptographic scheme as follows: 1. Generate a Key of N random bits 2. Plaintext ^ Key = Ciphertext 3. Ciphertext ^ Key = Plaintext This is called one-time pad (OTP) and it has its limitations. Types of Ciphers: 1. Symmetric: both sides share the same key 1. Stream: data encrypted byte-wise 2. Block: data encrypted block-wise 2. Asymmetric: both sides has pair of keys Stream Ciphers: RC4: used in SSL. Operation similar to Documented artifact: If D = A^B Then A = D^B And B = D^A

**Expected:** output.

### 3. Crypto Crash Course (command 2)

XOR has a property that makes it important for crypto: So we can produce a cryptographic scheme as follows: 1. Generate a Key of N random bits 2. Plaintext ^ Key = Ciphertext 3. Ciphertext ^ Key = Plaintext This is called one-time pad (OTP) and it has its limitations. Types of Ciphers: 1. Symmetric: both sides share the same key 1. Stream: data encrypted byte-wise 2. Block: data encrypted block-wise 2. Asymmetric: both sides has pair of keys Stream Ciphers: RC4: used in SSL. Operation similar to Documented artifact: A ^ C = A' B ^ C = B' A' ^ B' = (A^C) ^ (B^C) A' ^ B' = A ^ B # Thus, if we have encrypted text B' # We can generate A and A' to get B

**Expected:** output.

## Placeholders to review

`MODE_CBC`, `IV456`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
