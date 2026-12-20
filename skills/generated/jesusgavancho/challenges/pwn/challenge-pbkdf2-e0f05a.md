---
id: challenge-pbkdf2-e0f05a
name: pbkdf2
description: PBKDF2 is part of PKCS#5 v2.0. The format is as follows: To create the hash based on this, run the following commands. Now crack the hash using Hashcat.
category: pwn
triggers: [pbkdf2, general, unknown]
tools: [python, hashcat, pycryptodome]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-49b7c662a329
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pbkdf2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-49b7c662a329.json` (`TECH-BE4C68150F38492B`)
**Source validation:** `imported`

## When to use

- pbkdf2
- general
- Unknown

## Steps

### 1. PBKDF2-HMAC-SHA256

PBKDF2 is part of PKCS#5 v2.0. The format is as follows: To create the hash based on this, run the following commands. Now crack the hash using Hashcat.

```bash
sha256:::

# ex.
sha256:10000:ayZoqdmIewDpUB:Ud6aAhvpw9RqZPt/0Rd0U9uPDKLOWKnYHAS+Lm07oqDWwDLw/U74P0jXQ0nsGW9O/jc=
```

### 2. PBKDF2-HMAC-SHA256 (command 2)

PBKDF2 is part of PKCS#5 v2.0. The format is as follows: To create the hash based on this, run the following commands. Now crack the hash using Hashcat.

```bash
echo 'sha256:10000:'$(echo '' | base64 | cut -c 1-14)':'$(echo 'password-string' | base64) > hash.txt
```

### 3. PBKDF2-HMAC-SHA256 (command 3)

PBKDF2 is part of PKCS#5 v2.0. The format is as follows: To create the hash based on this, run the following commands. Now crack the hash using Hashcat.

```bash
hashcat -m 10900 hash.txt wordlist.txt
```

### 4. Using PBKDF2 in Python

Reference: Pycryptodome Official Docs We can use PBKDF2 easily thanks of Pycryptodome. We need to install it first. Below is a Python script to derive keys from a password with PBKDF2.

```bash
pip install pycryptodome
```

### 5. Using PBKDF2 in Python (command 2)

Reference: Pycryptodome Official Docs We can use PBKDF2 easily thanks of Pycryptodome. We need to install it first. Below is a Python script to derive keys from a password with PBKDF2.

```python
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA512
from Crypto.Random import get_random_bytes

password = b'secret'
salt = get_random_bytes(16)
keys = PBKDF2(password, salt, 64, count=1000000, hmac_hash_module=SHA512)
key1 = keys[:32]
key2 = keys[32:]
print(f"key1: {key1.hex()}")
print(f"key2: {key2.hex()}")
```

## Placeholders to review

`KDF`, `PBKDF2`, `SHA512`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
