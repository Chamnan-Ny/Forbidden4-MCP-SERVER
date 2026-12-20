# CTF Crypto - Modern Cipher Attacks - AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49DD49FDE3D5BFE5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-cbc-nonce-strip-via-block-boundary-alignment-trend-micro-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A server encrypts nonce | padding | identity | timestamp with AES-CBC and returns (iv, ciphertext). If the attacker can choose padding such that the first *exactly one* AES block (16 bytes) holds the nonce, then shifting the IV forward by one block — reusing ciphertext[:16] as the new IV and ciphertext[16:] as the new ciphertext — yields a valid encryption of just identity | timestamp. No key is needed because CBC-mode decryption of block 2 is AES⁻¹(c[16:32]) XOR c[0:16], which is exactly the identity-and-timestamp plaintext once the nonce block is promoted to IV.

## Concept

Apply the documented AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A server encrypts nonce | padding | identity | timestamp with AES-CBC and returns (iv, ciphertext). If the attacker can choose padding such that the first *exactly one* AES block (
- AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018)

A server encrypts nonce | padding | identity | timestamp with AES-CBC and returns (iv, ciphertext). If the attacker can choose padding such that the first *exactly one* AES block (16 bytes) holds the nonce, then shifting the IV forward by one block — reusing ciphertext[:16] as the new IV and ciphertext[16:] as the new ciphertext — yields a valid encryption of just identity | timestamp. No key is needed because CBC-mode decryption of block 2 is AES⁻¹(c[16:32]) XOR c[0:16], which is exactly the identity-and-timestamp plaintext once the nonce block is promoted to IV.

### exploitation: AES-CBC Nonce Strip via Block Boundary Alignment (Trend Micro 2018)

Apply the documented aes-cbc nonce strip via block boundary alignment (trend micro 2018) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES
import os

key = os.urandom(16)

# Server builds plaintext and encrypts
def encrypt_with_nonce(identity, timestamp):
    nonce = os.urandom(8)
    padding = b"\x00" * 8          # brings nonce + padding to 16 bytes
    plaintext = nonce + padding + identity + timestamp
    iv = os.urandom(16)
    ct = AES.new(key, AES.MODE_CBC, iv).encrypt(plaintext)
    return iv, ct

iv, ct = encrypt_with_nonce(b"admin___________", b"2018-11-01T00:00")

# Attacker rewrites (iv', ct') to drop the nonce block
new_iv = ct[:16]
new_ct = ct[16:]
recovered = AES.new(key, AES.MODE_CBC, new_iv).decrypt(new_ct)
assert recovered.startswith(b"admin")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-cbc-nonce-strip-via-block-boundary-alignment-trend-micro-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
