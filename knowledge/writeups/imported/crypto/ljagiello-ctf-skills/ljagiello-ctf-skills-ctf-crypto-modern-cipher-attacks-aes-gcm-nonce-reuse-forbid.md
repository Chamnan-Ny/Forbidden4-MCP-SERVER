# CTF Crypto - Modern Cipher Attacks - AES-GCM Nonce Reuse / Forbidden Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02CDF5372ED388D9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-gcm-nonce-reuse-forbidden-attack
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

AES-GCM (Galois/Counter Mode) combines AES-CTR encryption with a GHASH polynomial authentication tag. Reusing a nonce with the same key is catastrophic -- it enables both plaintext recovery AND authentication key recovery.

## Concept

Apply the documented AES-GCM Nonce Reuse / Forbidden Attack technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-GCM Nonce Reuse / Forbidden Attack technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- AES-GCM (Galois/Counter Mode) combines AES-CTR encryption with a GHASH polynomial authentication tag. Reusing a nonce with the same key is catastrophic -- it enables both plaintext
- AES-GCM Nonce Reuse / Forbidden Attack

## Tools

python, pycryptodome, sage

## Phases

### analysis: Recognize AES-GCM Nonce Reuse / Forbidden Attack

AES-GCM (Galois/Counter Mode) combines AES-CTR encryption with a GHASH polynomial authentication tag. Reusing a nonce with the same key is catastrophic -- it enables both plaintext recovery AND authentication key recovery.

### exploitation: AES-GCM Nonce Reuse / Forbidden Attack

Apply the documented aes-gcm nonce reuse / forbidden attack technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES
# Pure-Python GHASH over GF(2^128) using pycryptodome / galois
# GHASH is polynomial evaluation; use galois or manual GF(2^128) arithmetic

def xor(a, b): return bytes(x ^ y for x, y in zip(a, b))

# Given: two (ciphertext, tag, nonce) pairs with same nonce
# Step 1: Recover plaintext via CTR keystream reuse
keystream = xor(known_plaintext, ciphertext1)
plaintext2 = xor(keystream, ciphertext2)

# Step 2: Recover GHASH auth key H
# GHASH(H, aad, ciphertext) = sum blocks * H^{n-i+1} over GF(2^128).
# Long messages: pip install galois + factor P(H)=T1-T2-GHASH_diff(H),
# or use nonce-disrespect tool. 1-block case below needs nothing else:
# verified end-to-end against real AES-GCM (forge passes decrypt_and_verify).
_MASK128 = (1 > (127 - i)) & 1:
            z ^= v
        lsb = v & 1
        v >>= 1
        if lsb:
            v ^= 0xE1000000000000000000000000000000
    return z & _MASK128

def _gpow(a, e):
    r = 1 >= 1
    return r

def ginv(a):
    return _gpow(a, (1 << 128) - 2)  # Fermat, single-primitive

def _gsqrt(a):
    for _ in range(127):  # a^(2^127): sqrt in char 2, single-primitive
        a = gmul(a, a)
    return a

# 1-block empty-AAD: GHASH = ((C*H) ^ L)*H with L = 128-bit length block,
# so T1 ^ T2 = (C1 ^ C2)*H^2 -- quadratic, solve H^2 then sqrt.
def ghash_recover_h_1block(c1, c2, t1, t2):
    d = (int.from_bytes(c1, "big") ^ int.from_bytes(c2, "big")) & _MASK128
    t = (int.from_bytes(t1, "big") ^ int.from_bytes(t2, "big")) & _MASK128
    if d == 0:
        raise ValueError("ciphertexts identical -- need distinct blocks")
    return _gsqrt(gmul(t, ginv(d)))  # H as int; verify by recomputing tag

# Step 3: Forge tags for arbitrary messages
# GHASH(H, aad, ciphertext) computed with recovered H
```

### analysis: AES-GCM Nonce Reuse / Forbidden Attack (implementation 2)

Apply the documented aes-gcm nonce reuse / forbidden attack technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES
from sage.all import GF, PolynomialRing

# Given: two (ciphertext, tag, nonce) pairs with same nonce
# Step 1: Recover plaintext via CTR keystream reuse
keystream = xor(known_plaintext, ciphertext1)
plaintext2 = xor(keystream, ciphertext2)

# Step 2: Recover GHASH auth key H
# Construct tag difference polynomial in GF(2^128)
F = GF(2**128, 'x', modulus=...)  # GCM polynomial
# T1 XOR T2 = P(H) where P is polynomial from ciphertext difference
# Factor P(H) = 0 to find H candidates
# Verify H against known tags

# Step 3: Forge tags for arbitrary messages
# GHASH(H, aad, ciphertext) computed with recovered H
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-gcm-nonce-reuse-forbidden-attack

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
