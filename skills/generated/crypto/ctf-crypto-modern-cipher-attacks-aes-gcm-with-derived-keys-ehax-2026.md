---
id: ctf-crypto-modern-cipher-attacks-aes-gcm-with-derived-keys-ehax-2026
name: CTF Crypto - Modern Cipher Attacks - AES-GCM with Derived Keys (EHAX 2026)
description: Final decryption step after recovering a secret (e.g., from LWE, key exchange). Session nonce and AES key derived via SHA-256 hashing of the recovered secret.
category: crypto
triggers: [aes-gcm with derived keys ehax 2026, aes, crypto, ctf, modern, cipher, attacks, aes-gcm, derived, keys]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-aes-gcm-with-derived-keys
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks - AES-GCM with Derived Keys (EHAX 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-aes-gcm-with-derived-keys.json` (`TECH-56276783AF29B4D8`)
**Source validation:** `tested`

## When to use

- AES-GCM with Derived Keys (EHAX 2026)
- aes
- crypto

## Steps

### 1. Recognize AES-GCM with Derived Keys (EHAX 2026)

Final decryption step after recovering a secret (e.g., from LWE, key exchange). Session nonce and AES key derived via SHA-256 hashing of the recovered secret.

### 2. AES-GCM with Derived Keys (EHAX 2026)

Apply the documented aes-gcm with derived keys (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
import hashlib
from Crypto.Cipher import AES

# Common key derivation chain:
# 1. Recover secret bytes (s_bytes) from crypto challenge
# 2. Unwrap session nonce: nonce = wrapped_nonce XOR SHA256(s_bytes)[:nonce_len]
# 3. Derive AES key: key = SHA256(s_bytes + session_nonce)
# 4. Decrypt AES-GCM

def decrypt_with_derived_key(s_bytes, wrapped_nonce, ciphertext, aes_nonce, tag, nonce_len=16):
    secret_hash = hashlib.sha256(s_bytes).digest()
    session_nonce = bytes(a ^ b for a, b in zip(wrapped_nonce, secret_hash[:nonce_len]))
    aes_key = hashlib.sha256(s_bytes + session_nonce).digest()
    cipher = AES.new(aes_key, AES.MODE_GCM, nonce=aes_nonce)
    return cipher.decrypt_and_verify(ciphertext, tag)
```

## Placeholders to review

`SHA256`, `GCM`, `MODE_GCM`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
