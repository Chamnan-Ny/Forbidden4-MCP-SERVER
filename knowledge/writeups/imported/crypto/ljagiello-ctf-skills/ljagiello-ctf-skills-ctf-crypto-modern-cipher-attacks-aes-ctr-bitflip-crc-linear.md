# CTF Crypto - Modern Cipher Attacks - AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8A869E95601E204`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-ctr-bitflip-crc-linearity-signature-forgery-hxp-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

AES-CTR allows targeted plaintext modification via XOR. CRC is linear w.r.t. XOR: CRC(A ^ B) = CRC(A) ^ CRC(B) ^ CRC(zeros). Flip {admin: 0} to {admin: 1} in ciphertext and fix the encrypted CRC:

## Concept

Apply the documented AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- AES-CTR allows targeted plaintext modification via XOR. CRC is linear w.r.t. XOR: CRC(A ^ B) = CRC(A) ^ CRC(B) ^ CRC(zeros). Flip {admin: 0} to {admin: 1} in ciphertext and fix the
- AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017)

## Tools

python

## Phases

### analysis: Recognize AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017)

AES-CTR allows targeted plaintext modification via XOR. CRC is linear w.r.t. XOR: CRC(A ^ B) = CRC(A) ^ CRC(B) ^ CRC(zeros). Flip {admin: 0} to {admin: 1} in ciphertext and fix the encrypted CRC:

### exploitation: AES-CTR Bitflip + CRC Linearity Signature Forgery (hxp CTF 2017)

Apply the documented aes-ctr bitflip + crc linearity signature forgery (hxp ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
import binascii
# X = desired_plaintext XOR original_plaintext (flip bit)
X = b'\x00' * offset + b'\x01' + b'\x00' * remaining
crc_diff = binascii.crc32(X) ^ binascii.crc32(b'\x00' * len(X))
# New ciphertext = old_ciphertext XOR X (for data portion)
# New CRC ciphertext = old_CRC_ciphertext XOR pack(crc_diff)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-ctr-bitflip-crc-linearity-signature-forgery-hxp-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
