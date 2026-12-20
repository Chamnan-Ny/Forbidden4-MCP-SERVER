---
id: ctf-crypto-classic-ciphers-two-byte-nibble-reassembly-with-random-padding-trend-micro-2018
name: CTF Crypto - Classic Ciphers - Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)
description: Custom encoding outputs two bytes for every input byte, where each input byte is split into high and low nibbles, and each nibble is padded with a random high nibble. Recover the original by masking low nibbles and recombining.
category: crypto
triggers: [two-byte nibble reassembly with random padding trend micro 2, general, crypto, ctf, classic, ciphers, two-byte, nibble, reassembly, random]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-two-byte-nibble-reassembly-with
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-two-byte-nibble-reassembly-with.json` (`TECH-48AC3A9DBE818378`)
**Source validation:** `tested`

## When to use

- Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)
- general
- crypto

## Steps

### 1. Recognize Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

Custom encoding outputs two bytes for every input byte, where each input byte is split into high and low nibbles, and each nibble is padded with a random high nibble. Recover the original by masking low nibbles and recombining.

### 2. Two-Byte Nibble Reassembly with Random Padding (Trend Micro 2018)

Apply the documented two-byte nibble reassembly with random padding (trend micro 2018) technique with challenge-specific parameters and inspect the result.

```python
def decode(src):
    return bytes(((src[2*i] & 0xf) << 4) | (src[2*i+1] & 0xf)
                 for i in range(len(src)//2))
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
