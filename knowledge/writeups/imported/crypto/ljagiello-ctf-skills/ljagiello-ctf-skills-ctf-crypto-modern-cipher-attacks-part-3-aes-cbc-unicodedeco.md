# CTF Crypto - Modern Cipher Attacks (Part 3) - AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0CC512B2E1D116A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#aes-cbc-unicodedecodeerror-side-channel-oracle-kaspersky-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server decrypts AES-CBC ciphertext and attempts to UTF-8 decode the result. Invalid UTF-8 sequences raise a UnicodeDecodeError (or equivalent). This error is distinguishable from other errors (e.g., application-level errors), creating a decryption oracle analogous to a padding oracle.

## Concept

Apply the documented AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server decrypts AES-CBC ciphertext and attempts to UTF-8 decode the result. Invalid UTF-8 sequences raise a UnicodeDecodeError (or equivalent). This error is distinguishable from o
- AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017)

## Tools

python

## Phases

### analysis: Recognize AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017)

Server decrypts AES-CBC ciphertext and attempts to UTF-8 decode the result. Invalid UTF-8 sequences raise a UnicodeDecodeError (or equivalent). This error is distinguishable from other errors (e.g., application-level errors), creating a decryption oracle analogous to a padding oracle.

### exploitation: AES-CBC UnicodeDecodeError Side-Channel Oracle (Kaspersky 2017)

Apply the documented aes-cbc unicodedecodeerror side-channel oracle (kaspersky 2017) technique with challenge-specific parameters and inspect the result.

```python
# CBC bit-flip oracle using UTF-8 validity
for guess in range(256):
    modified = bytearray(prev_block)
    modified[pos] = known_intermediate[pos] ^ guess  # produce desired output byte
    if not unicode_error(modified_block + target_block):
        plaintext_byte = guess  # valid UTF-8 at this position
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#aes-cbc-unicodedecodeerror-side-channel-oracle-kaspersky-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
