---
id: ctf-crypto-classic-ciphers-16-byte-xor-block-cipher-structural-reversal-h4ckc0n-2018
name: CTF Crypto - Classic Ciphers - 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)
description: (custom XOR block cipher): Encryption operates on 16-byte blocks split into four 4-byte lanes. Each output byte is an XOR of several input bytes from the same block; one lane can be recovered as the XOR of the other three.
category: crypto
triggers: [16-byte xor block cipher structural reversal h4ckc0n 2018, aes, crypto, ctf, classic, ciphers, byte, xor, block, cipher]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-classic-ciphers-16-byte-xor-block-cipher-structu
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Classic Ciphers - 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-classic-ciphers-16-byte-xor-block-cipher-structural-reversal-h4ckc-ed80408.json` (`TECH-239F8F66267BC14E`)
**Source validation:** `tested`

## When to use

- 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)
- aes
- crypto

## Steps

### 1. Recognize 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

(custom XOR block cipher): Encryption operates on 16-byte blocks split into four 4-byte lanes. Each output byte is an XOR of several input bytes from the same block; one lane can be recovered as the XOR of the other three.

### 2. 16-Byte XOR Block Cipher Structural Reversal (h4ckc0n 2018)

Apply the documented 16-byte xor block cipher structural reversal (h4ckc0n 2018) technique with challenge-specific parameters and inspect the result.

```python
def decrypt(ciphertext):
    out = bytearray()
    for i in range(0, len(ciphertext), 16):
        for j in range(4):
            xorsum = 0
            for k in range(4):
                if k != j:
                    for l in range(i + k*4, i + k*4 + 4):
                        xorsum ^= ciphertext[l]
            for m in range(i + j*4, i + j*4 + 4):
                out.append(ciphertext[m] ^ xorsum)
    return bytes(out)
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
