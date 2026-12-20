---
id: ctf-crypto-classic-ciphers-polybius-square-cipher-qiwi-infosec-2016
name: CTF Crypto - Classic Ciphers - Polybius Square Cipher (Qiwi-Infosec 2016)
description: 5x5 grid cipher where each letter maps to a two-digit coordinate (row, column). I/J typically share a cell.
category: crypto
triggers: [polybius square cipher qiwi-infosec 2016, general, crypto, ctf, classic, ciphers, polybius, square, cipher, qiwi-infosec]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-polybius-square-cipher-qiwi-info
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - Polybius Square Cipher (Qiwi-Infosec 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-polybius-square-cipher-qiwi-infosec-2016-0bb012a.json` (`TECH-1232AA20A0B26534`)
**Source validation:** `tested`

## When to use

- Polybius Square Cipher (Qiwi-Infosec 2016)
- general
- crypto

## Steps

### 1. Recognize Polybius Square Cipher (Qiwi-Infosec 2016)

5x5 grid cipher where each letter maps to a two-digit coordinate (row, column). I/J typically share a cell.

### 2. Polybius Square Cipher (Qiwi-Infosec 2016)

Apply the documented polybius square cipher (qiwi-infosec 2016) technique with challenge-specific parameters and inspect the result.

```python
import string

def polybius_decrypt(ciphertext, key="ABCDEFGHIKLMNOPQRSTUVWXYZ"):
    """Decrypt Polybius square cipher (pairs of digits 1-5)"""
    grid = {}
    for i, ch in enumerate(key):
        row, col = i // 5 + 1, i % 5 + 1
        grid[(row, col)] = ch

    digits = [int(d) for d in ciphertext if d.isdigit()]
    plaintext = ""
    for i in range(0, len(digits), 2):
        plaintext += grid.get((digits[i], digits[i+1]), '?')
    return plaintext

# Example: "5211251521531412" -> pairs (5,2)(1,1)(2,5)(1,5)(2,1)(5,3)(1,4)(1,2)
print(polybius_decrypt("5211251521531412"))
```

## Placeholders to review

`ABCDEFGHIKLMNOPQRSTUVWXYZ`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
