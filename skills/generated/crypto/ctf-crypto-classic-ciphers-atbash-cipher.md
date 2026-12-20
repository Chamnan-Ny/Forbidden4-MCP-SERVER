---
id: ctf-crypto-classic-ciphers-atbash-cipher
name: CTF Crypto - Classic Ciphers - Atbash Cipher
description: Simple substitution: AZ, BY, CX, etc.
category: crypto
triggers: [atbash cipher, general, crypto, ctf, classic, ciphers, atbash, cipher]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-atbash-cipher-6014255
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - Atbash Cipher

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-atbash-cipher-6014255.json` (`TECH-81C54CCC5C729FA1`)
**Source validation:** `tested`

## When to use

- Atbash Cipher
- general
- crypto

## Steps

### 1. Recognize Atbash Cipher

Simple substitution: AZ, BY, CX, etc.

### 2. Atbash Cipher

Apply the documented atbash cipher technique with challenge-specific parameters and inspect the result.

```python
def atbash(text):
    return ''.join(
        chr(ord('Z') - (ord(c.upper()) - ord('A'))) if c.isalpha() else c
        for c in text
    )
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
