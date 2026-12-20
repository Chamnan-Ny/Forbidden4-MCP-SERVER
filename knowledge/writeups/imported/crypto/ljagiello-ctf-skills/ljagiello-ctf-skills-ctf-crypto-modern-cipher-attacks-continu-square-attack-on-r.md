# CTF Crypto - Modern Cipher Attacks (Continued) - Square Attack on Reduced-Round AES (0CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1080CB56250429AB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#square-attack-on-reduced-round-aes-0ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

4-round AES is vulnerable to the square (integral) attack. Choose 256 plaintexts differing in one byte (a "lambda set"). After 3 rounds, the XOR sum at any byte position equals 0. Guess one byte of the last round key and partially decrypt -- if XOR sum is 0, the guess is correct.

## Concept

Apply the documented Square Attack on Reduced-Round AES (0CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Square Attack on Reduced-Round AES (0CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 4-round AES is vulnerable to the square (integral) attack. Choose 256 plaintexts differing in one byte (a "lambda set"). After 3 rounds, the XOR sum at any byte position equals 0.
- Square Attack on Reduced-Round AES (0CTF 2016)

## Tools

python

## Phases

### analysis: Recognize Square Attack on Reduced-Round AES (0CTF 2016)

4-round AES is vulnerable to the square (integral) attack. Choose 256 plaintexts differing in one byte (a "lambda set"). After 3 rounds, the XOR sum at any byte position equals 0. Guess one byte of the last round key and partially decrypt -- if XOR sum is 0, the guess is correct.

### exploitation: Square Attack on Reduced-Round AES (0CTF 2016)

Apply the documented square attack on reduced-round aes (0ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
# For each byte position in the last round key:
for candidate in range(256):
    xor_sum = 0
    for ct in ciphertexts:
        xor_sum ^= inv_sub_bytes(ct[pos] ^ candidate)
    if xor_sum == 0:
        key_byte = candidate  # correct guess
# Reduces 2^128 key recovery to ~16 * 256 = 4096 operations
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#square-attack-on-reduced-round-aes-0ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
