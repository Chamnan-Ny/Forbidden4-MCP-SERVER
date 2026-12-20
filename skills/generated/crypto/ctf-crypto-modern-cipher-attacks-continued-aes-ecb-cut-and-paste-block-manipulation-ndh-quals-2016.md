---
id: ctf-crypto-modern-cipher-attacks-continued-aes-ecb-cut-and-paste-block-manipulation-ndh-quals-2016
name: CTF Crypto - Modern Cipher Attacks (Continued) - AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)
description: (Toil33t): Server encrypts JSON session data in AES-ECB mode. Fields like is_admin: false span predictable block boundaries. Construct chosen plaintext blocks via registration, then splice ciphertext blocks to change false to true.
category: crypto
triggers: [aes-ecb cut-and-paste block manipulation ndh quals 2016, aes, crypto, ctf, modern, cipher, attacks, continued, aes-ecb, cut-and-paste]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-aes-ecb-cut-and-pa
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks (Continued) - AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-continu-aes-ecb-cut-and-paste-block-manipulation-ndh-quals-fdd6b51.json` (`TECH-3D55A7429A1CAA89`)
**Source validation:** `tested`

## When to use

- AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)
- aes
- crypto

## Steps

### 1. Recognize AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

(Toil33t): Server encrypts JSON session data in AES-ECB mode. Fields like is_admin: false span predictable block boundaries. Construct chosen plaintext blocks via registration, then splice ciphertext blocks to change false to true.

### 2. AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

Apply the documented aes-ecb cut-and-paste block manipulation (ndh quals 2016) technique with challenge-specific parameters and inspect the result.

```python
# Align "true" at start of a block using space padding (JSON ignores whitespace)
# Original:  {"username": "AA", "is_admin": false, "email": ""}
# Target:    {"username": "AA", "is_admin":            true, "email": ""}
#                                              ^-- 16-byte block boundary

# Get the "            true" block from:
username = "AAA" + " " * 12 + "true"
# Extract block 2 of the resulting ciphertext

# Get prefix blocks from a short username
# Get suffix block from a padded username
# Concatenate: prefix_blocks + true_block + suffix_block
```

## Placeholders to review

`AAA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
