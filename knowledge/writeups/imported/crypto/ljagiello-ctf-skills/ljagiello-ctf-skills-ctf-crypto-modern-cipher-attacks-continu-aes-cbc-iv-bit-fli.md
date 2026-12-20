# CTF Crypto - Modern Cipher Attacks (Continued) - AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3AF32435F557BCB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-cbc-iv-bit-flip-authentication-bypass-google-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Eucalypt Forest): Server encrypts JSON session blob under AES-CBC and returns both IV and ciphertext as a cookie. No integrity check (no MAC/HMAC). Flip bits in the IV to change the first plaintext block.

## Concept

Apply the documented AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Eucalypt Forest): Server encrypts JSON session blob under AES-CBC and returns both IV and ciphertext as a cookie. No integrity check (no MAC/HMAC). Flip bits in the IV to change t
- AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016)

## Tools

python

## Phases

### analysis: Recognize AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016)

(Eucalypt Forest): Server encrypts JSON session blob under AES-CBC and returns both IV and ciphertext as a cookie. No integrity check (no MAC/HMAC). Flip bits in the IV to change the first plaintext block.

### exploitation: AES-CBC IV Bit-Flip Authentication Bypass (Google CTF 2016)

Apply the documented aes-cbc iv bit-flip authentication bypass (google ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
import binascii
cookie = binascii.unhexlify(auth_cookie)
iv = bytearray(cookie[:16])
ciphertext = cookie[16:]

# Flip LSB of byte at position where 'a'/'`' appears in first block
# Position depends on JSON structure: {"username":"`dmin"}
# 'a' (0x61) vs '`' (0x60) differ only in bit 0
target_pos = 13  # position of first char of username in block
iv[target_pos] ^= 0x01

forged = binascii.hexlify(bytes(iv) + ciphertext)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-cbc-iv-bit-flip-authentication-bypass-google-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
