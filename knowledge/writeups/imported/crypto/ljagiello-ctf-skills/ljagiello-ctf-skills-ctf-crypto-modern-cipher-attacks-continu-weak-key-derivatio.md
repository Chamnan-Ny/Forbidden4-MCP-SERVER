# CTF Crypto - Modern Cipher Attacks (Continued) - Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DBE1D5769F1802F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#weak-key-derivation-via-public-key-hash-xor-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(ran-somewhere): Hybrid RSA+AES encryption where the AES key is derived as SHA256(DER_encoded_public_key) XOR seed, with the seed hardcoded or predictable. Since the public key is public, the AES key is fully recoverable without the RSA private key.

## Concept

Apply the documented Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (ran-somewhere): Hybrid RSA+AES encryption where the AES key is derived as SHA256(DER_encoded_public_key) XOR seed, with the seed hardcoded or predictable. Since the public key is
- Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026)

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026)

(ran-somewhere): Hybrid RSA+AES encryption where the AES key is derived as SHA256(DER_encoded_public_key) XOR seed, with the seed hardcoded or predictable. Since the public key is public, the AES key is fully recoverable without the RSA private key.

### exploitation: Weak Key Derivation via Public Key Hash XOR (BSidesSF 2026)

Apply the documented weak key derivation via public key hash xor (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES
from hashlib import sha256

# Public key is available
pubkey = RSA.import_key(open("public.pem").read())
der_bytes = pubkey.export_key("DER")

# Seed from challenge (hardcoded/predictable)
seed = b'BSidesSFCTF2026!'

# Derive AES key the same way the encryptor did
key_hash = sha256(der_bytes).digest()
aes_key = bytes(a ^ b for a, b in zip(key_hash, seed.ljust(32, b'\x00')))

# Decrypt
ct = open("flag.enc", "rb").read()
iv, ct_body = ct[:16], ct[16:]
cipher = AES.new(aes_key, AES.MODE_CBC, iv)
plaintext = cipher.decrypt(ct_body)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#weak-key-derivation-via-public-key-hash-xor-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
