# ChaCha Slide picoCTF 2025 Solution - picoctf 2025 chacha slide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-447FBA1866BBF872`
> Repository: url/picoctfsolutions-com-372a4c09d1
> Original path: https://picoctfsolutions.com/picoctf-2025-chacha-slide
> Source: https://picoctfsolutions.com/picoctf-2025-chacha-slide
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The server encrypts two messages with ChaCha20-Poly1305 using the same nonce. This nonce reuse lets you recover the Poly1305 authentication key and forge a valid ciphertext+tag pair for any message you choose.

## Concept

The server encrypts two messages with ChaCha20-Poly1305 using the same nonce. This nonce reuse lets you recover the Poly1305 authentication key and forge a valid ciphertext+tag pair for any message you choose.

## Objective

Apply the documented picoctf 2025 chacha slide technique when a challenge shows the same pattern.

## Prerequisites

- AES DecryptorDecrypt AES-CBC, AES-GCM, AES-CTR, and AES-ECB ciphertexts with a known key and IV. Hex / base64 / UTF-8 inputs, AES-128/192/256, PKCS#7 padding.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The server encrypts two messages with ChaCha20-Poly1305 using the same nonce. This nonce reuse lets you recover the Poly1305 authentication key and forge a valid ciphertext+tag pai
- picoctf 2025 chacha slide

## Tools

netcat, python, pwntools, strings, sage

## Phases

### analysis: Recognize picoctf 2025 chacha slide

The server encrypts two messages with ChaCha20-Poly1305 using the same nonce. This nonce reuse lets you recover the Poly1305 authentication key and forge a valid ciphertext+tag pair for any message you choose.

### exploitation: picoctf 2025 chacha slide

Apply the documented picoctf 2025 chacha slide technique with challenge-specific parameters and inspect the result.

```bash
nc
 verbal-sleep.picoctf.net
```

### analysis: picoctf 2025 chacha slide (implementation 2)

Apply the documented picoctf 2025 chacha slide technique with challenge-specific parameters and inspect the result.

```bash
pip
 install
 pwntools
```

### analysis: picoctf 2025 chacha slide (implementation 3)

Apply the documented picoctf 2025 chacha slide technique with challenge-specific parameters and inspect the result.

**Expected:** sage
 --version
   # optional: SageMath gives you .roots() over GF(2^130 - 5) for free

## Source

- Repository: `url/picoctfsolutions-com-372a4c09d1`
- Path: `https://picoctfsolutions.com/picoctf-2025-chacha-slide`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-chacha-slide

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
