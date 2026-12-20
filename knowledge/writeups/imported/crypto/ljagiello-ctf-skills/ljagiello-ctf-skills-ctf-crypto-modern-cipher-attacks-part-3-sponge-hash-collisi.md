# CTF Crypto - Modern Cipher Attacks (Part 3) - Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1766186110576DEA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#sponge-hash-collision-via-meet-in-the-middle-on-partial-state-bkp-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A custom sponge hash uses AES with a known key, XORing 10-byte message blocks into a 16-byte state. Since only 10 of 16 state bytes are controllable per block, a direct preimage requires ~2^48 work. Meet-in-the-middle reduces this: precompute 2^24 forward AES encryptions keyed on their last 6 bytes, then search backward decryptions for matches in those 6 bytes.

## Concept

Apply the documented Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A custom sponge hash uses AES with a known key, XORing 10-byte message blocks into a 16-byte state. Since only 10 of 16 state bytes are controllable per block, a direct preimage re
- Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017)

A custom sponge hash uses AES with a known key, XORing 10-byte message blocks into a 16-byte state. Since only 10 of 16 state bytes are controllable per block, a direct preimage requires ~2^48 work. Meet-in-the-middle reduces this: precompute 2^24 forward AES encryptions keyed on their last 6 bytes, then search backward decryptions for matches in those 6 bytes.

### exploitation: Sponge Hash Collision via Meet-in-the-Middle on Partial State (BKP 2017)

Apply the documented sponge hash collision via meet-in-the-middle on partial state (bkp 2017) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES
import os

aes = AES.new(b'\x00' * 16, AES.MODE_ECB)
forward = {}

# Forward: compute AES(random_10_bytes || 0x00*6), key on last 6 bytes
for _ in range(2**24):
    block = os.urandom(10) + b'\x00' * 6
    enc = aes.encrypt(block)
    forward[enc[-6:]] = block

# Backward: compute AES_dec(target XOR random_c), check last 6 bytes
target_state = b'\x77\x40\x56\x0a\x1d\x64'  # target hash
for _ in range(2**24):   # same order as the forward table; 2^40 is 65536x the claim
    c_block = os.urandom(10) + target_state
    dec = aes.decrypt(c_block)
    if dec[-6:] in forward:
        a_block = forward[dec[-6:]]
        b_block = xor(aes.encrypt(a_block), dec)  # middle block
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#sponge-hash-collision-via-meet-in-the-middle-on-partial-state-bkp-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
