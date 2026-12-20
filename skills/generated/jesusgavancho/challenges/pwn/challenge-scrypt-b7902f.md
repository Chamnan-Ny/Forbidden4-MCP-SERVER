---
id: challenge-scrypt-b7902f
name: scrypt
description: We can use scrypt easily thanks of Pycryptodome. We need to install it first. Below is a Python script to derive a key from a password with scrypt.
category: pwn
triggers: [scrypt, general, unknown]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-7f48af34312b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# scrypt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-7f48af34312b.json` (`TECH-271F1EA06A5DE001`)
**Source validation:** `imported`

## When to use

- scrypt
- general
- Unknown

## Steps

### 1. Using Scrypt in Python

We can use scrypt easily thanks of Pycryptodome. We need to install it first. Below is a Python script to derive a key from a password with scrypt.

```python
pip install pycryptodome
```

### 2. Using Scrypt in Python (command 2)

We can use scrypt easily thanks of Pycryptodome. We need to install it first. Below is a Python script to derive a key from a password with scrypt.

```python
from Crypto.Protocol.KDF import scrypt
from Crypto.Random import get_random_bytes

password = b'secret'
salt = get_random_bytes(16)
key = scrypt(password, salt, 16, N=2**14, r=8, p=1)
print(f"key: {key.hex()}")
```

## Placeholders to review

`KDF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
