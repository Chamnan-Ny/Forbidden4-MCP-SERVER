---
id: challenge-bcrypt-1294b5
name: bcrypt
description: Reference: https://pycryptodome.readthedocs.io/en/latest/src/protocol/kdf.html#bcrypt To create a bcrypt hash, To check them,
category: pwn
triggers: [bcrypt, general, unknown]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-75e7d0078def
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# bcrypt

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-75e7d0078def.json` (`TECH-60EA47A30D697B7B`)
**Source validation:** `imported`

## When to use

- bcrypt
- general
- Unknown

## Steps

### 1. Using Bcrypt in Python

Reference: https://pycryptodome.readthedocs.io/en/latest/src/protocol/kdf.html#bcrypt To create a bcrypt hash, To check them,

```python
from base64 import b64encode
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import bcrypt

password = b"secret"
b64pwd = b64encode(SHA256.new(password).digest())
bcrypt_hash = bcrypt(b64pwd, 12)
print(f"hash: {bcrypt_hash}")
```

### 2. Using Bcrypt in Python (command 2)

Reference: https://pycryptodome.readthedocs.io/en/latest/src/protocol/kdf.html#bcrypt To create a bcrypt hash, To check them,

```python
from base64 import b64encode
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import bcrypt, bcrypt_check, _bcrypt_hash

password = b"secret"
# Specify the hash generated
bcrypt_hash = b"$2a$12$F86jMkaNbEm8lPm6q6zbCuiIGOAsz4azBZkAeSalFYXjctIjiQG1C"

try:
    b64pwd = b64encode(SHA256.new(password).digest())
    bcrypt_check(b64pwd, bcrypt_hash)
    print("Password is correct")
except ValueError:
    print("Incorrect password")
```

## Placeholders to review

`SHA256`, `KDF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
