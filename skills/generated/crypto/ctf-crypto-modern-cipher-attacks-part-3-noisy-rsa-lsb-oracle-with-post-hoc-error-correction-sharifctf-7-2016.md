---
id: ctf-crypto-modern-cipher-attacks-part-3-noisy-rsa-lsb-oracle-with-post-hoc-error-correction-sharifctf-7-2016
name: CTF Crypto - Modern Cipher Attacks (Part 3) - Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)
description: Extension of the RSA LSB oracle binary search when the oracle occasionally returns incorrect results. Run the standard LSB oracle attack, then inspect decoded bytes. Non-ASCII or unexpected charset values indicate an oracle error within the last ~8 bits. Try single bit-flips at nearby oracle positions; the correct flip fixes the entire remaining decryption.
category: crypto
triggers: [noisy rsa lsb oracle with post-hoc error correction sharifct, rsa, crypto, ctf, modern, cipher, attacks, part, noisy, lsb]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-part-3-noisy-rsa-lsb-oracl
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Crypto - Modern Cipher Attacks (Part 3) - Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-crypto-modern-cipher-attacks-part-3-noisy-rsa-lsb-oracle-with-post-hoc-error-correctio-4f7b488.json` (`TECH-DA5C20EC32FA1D3D`)
**Source validation:** `tested`

## When to use

- Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)
- rsa
- crypto

## Steps

### 1. Recognize Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

Extension of the RSA LSB oracle binary search when the oracle occasionally returns incorrect results. Run the standard LSB oracle attack, then inspect decoded bytes. Non-ASCII or unexpected charset values indicate an oracle error within the last ~8 bits. Try single bit-flips at nearby oracle positions; the correct flip fixes the entire remaining decryption.

### 2. Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

Apply the documented noisy rsa lsb oracle with post-hoc error correction (sharifctf 7 2016) technique with challenge-specific parameters and inspect the result.

```python
def lsb_oracle_attack(ciphertext, e, n, oracle_fn, flips=None):
    """Recover plaintext from RSA LSB oracle, with optional error correction."""
    flips = flips or []
    lower, upper = 0, n
    mult = 1
    for i in range(n.bit_length()):
        ciphertext = (ciphertext * pow(2, e, n)) % n
        result = oracle_fn(ciphertext)
        if i in flips:
            result = not result  # correct known oracle error
        mid = (lower + upper) // 2
        if result == 0:
            upper = mid
        else:
            lower = mid
    return lower
```

## Placeholders to review

`LSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
