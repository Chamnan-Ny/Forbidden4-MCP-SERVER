# CTF Crypto - Modern Cipher Attacks - CRC32 Collision-Based Signature Forgery (iCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DBDD60739367B1A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#crc32-collision-based-signature-forgery-ictf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

CRC32 is linear — appending 4 carefully chosen bytes to any message produces a target CRC32 value, enabling signature forgery without knowing the secret key.

## Concept

Apply the documented CRC32 Collision-Based Signature Forgery (iCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented CRC32 Collision-Based Signature Forgery (iCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- CRC32 is linear — appending 4 carefully chosen bytes to any message produces a target CRC32 value, enabling signature forgery without knowing the secret key.
- CRC32 Collision-Based Signature Forgery (iCTF 2013)

## Tools

python

## Phases

### analysis: Recognize CRC32 Collision-Based Signature Forgery (iCTF 2013)

CRC32 is linear — appending 4 carefully chosen bytes to any message produces a target CRC32 value, enabling signature forgery without knowing the secret key.

### exploitation: CRC32 Collision-Based Signature Forgery (iCTF 2013)

Apply the documented crc32 collision-based signature forgery (ictf 2013) technique with challenge-specific parameters and inspect the result.

```python
import struct, binascii

# CRC-32 (reflected, poly 0xEDB88320) is GF(2)-affine in the register and in the
# bytes fed in, so the 4-byte suffix is a linear system -- solve it, do not guess.
_TABLE = []
for _i in range(256):
    _c = _i
    for _ in range(8):
        _c = (_c >> 1) ^ 0xEDB88320 if _c & 1 else _c >> 1
    _TABLE.append(_c)

def _register(data):
    r = 0xFFFFFFFF
    for b in data:
        r = (r >> 8) ^ _TABLE[(r ^ b) & 0xFF]
    return r

def crc32_forge(data, target_crc, n=4):
    """Append n bytes so binascii.crc32(data + suffix) == target_crc."""
    def final(reg0, svec):
        r = reg0
        for b in svec:
            r = (r >> 8) ^ _TABLE[(r ^ b) & 0xFF]
        return r
    A = final(_register(data), [0] * n)      # register after data + 4 zero bytes
    B0 = final(0, [0] * n)
    cols = []
    for j in range(8 * n):                    # image of each suffix bit
        s = [0] * n; s[j // 8] = 1 > b) & 1) for b in range(32)]
    rhs = (target_crc ^ 0xFFFFFFFF) ^ A
    aug = [(rows[b], (rhs >> b) & 1) for b in range(32)]
    pivrow = {}
    for col in range(31, -1, -1):
        sel = next((r for r in range(32)
                    if (aug[r][0] >> col) & 1 and r not in pivrow.values()), None)
        if sel is None:
            continue
        pivrow[col] = sel
        for r in range(32):
            if r != sel and (aug[r][0] >> col) & 1:
                aug[r] = (aug[r][0] ^ aug[sel][0], aug[r][1] ^ aug[sel][1])
    sol = [0] * n
    for col, r in pivrow.items():
        if aug[r][1]:
            sol[col // 8] |= 1   crc32(forged) == target_sig
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#crc32-collision-based-signature-forgery-ictf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
