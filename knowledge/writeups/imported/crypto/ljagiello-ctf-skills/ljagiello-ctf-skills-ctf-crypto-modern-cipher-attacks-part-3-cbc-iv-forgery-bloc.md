# CTF Crypto - Modern Cipher Attacks (Part 3) - CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6728AD114B86BC68`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#cbc-iv-forgery-block-truncation-for-authentication-bypass-0ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Service encrypts MD5(padded_name) || padded_name with AES-CBC. The MD5 serves as an integrity check on login. Two attacks combine: (1) IV manipulation: XOR IV bytes to change the decrypted first block from the source MD5 to the target MD5. (2) Block truncation: register with pad(b"admin", 16) + 16_junk_bytes, then strip trailing ciphertext blocks — AES-CBC has no length field, so shorter ciphertext decrypts validly if PKCS7 padding is correct.

## Concept

Apply the documented CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Service encrypts MD5(padded_name) || padded_name with AES-CBC. The MD5 serves as an integrity check on login. Two attacks combine: (1) IV manipulation: XOR IV bytes to change the d
- CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017)

Service encrypts MD5(padded_name) || padded_name with AES-CBC. The MD5 serves as an integrity check on login. Two attacks combine: (1) IV manipulation: XOR IV bytes to change the decrypted first block from the source MD5 to the target MD5. (2) Block truncation: register with pad(b"admin", 16) + 16_junk_bytes, then strip trailing ciphertext blocks — AES-CBC has no length field, so shorter ciphertext decrypts validly if PKCS7 padding is correct.

### exploitation: CBC IV Forgery + Block Truncation for Authentication Bypass (0CTF 2017)

Apply the documented cbc iv forgery + block truncation for authentication bypass (0ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.Padding import pad

# Forge IV to flip MD5 from registered user to "admin"
source_md5 = md5(pad(b"admin", 16) + b"A"*16)
target_md5 = md5(pad(b"admin", 16))
new_iv = bytes(a ^ b ^ c for a, b, c in zip(original_iv, source_md5, target_md5))

# Strip last 2 blocks (junk + PKCS padding block)
forged_token = new_iv + ciphertext[16:-32]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#cbc-iv-forgery-block-truncation-for-authentication-bypass-0ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
