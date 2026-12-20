# CTF Crypto - Modern Cipher Attacks (Continued) - HMAC-CRC Linearity Attack (Boston Key Party 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59E060ED04928024`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hmac-crc-linearity-attack-boston-key-party-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

HMAC constructed with CRC as the hash function is completely broken because CRC is linear over GF(2). The key is directly recoverable from a single message-MAC pair via polynomial arithmetic over GF(2^64).

## Concept

Apply the documented HMAC-CRC Linearity Attack (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented HMAC-CRC Linearity Attack (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- HMAC constructed with CRC as the hash function is completely broken because CRC is linear over GF(2). The key is directly recoverable from a single message-MAC pair via polynomial
- HMAC-CRC Linearity Attack (Boston Key Party 2016)

## Tools

python

## Phases

### analysis: Recognize HMAC-CRC Linearity Attack (Boston Key Party 2016)

HMAC constructed with CRC as the hash function is completely broken because CRC is linear over GF(2). The key is directly recoverable from a single message-MAC pair via polynomial arithmetic over GF(2^64).

### exploitation: HMAC-CRC Linearity Attack (Boston Key Party 2016)

Apply the documented hmac-crc linearity attack (boston key party 2016) technique with challenge-specific parameters and inspect the result.

```python
# CRC is linear: CRC(a XOR b) = CRC(a) XOR CRC(b)
# HMAC-CRC(key, msg) = CRC(key_opad || CRC(key_ipad || msg))
# Rewrite as polynomial in GF(2): K = known_terms * inverse(x^(128+M) + x^128) mod CRC_POLY
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hmac-crc-linearity-attack-boston-key-party-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
