# CTF Crypto - Modern Cipher Attacks (Continued) - AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D55A7429A1CAA89`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-ecb-cut-and-paste-block-manipulation-ndh-quals-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Toil33t): Server encrypts JSON session data in AES-ECB mode. Fields like is_admin: false span predictable block boundaries. Construct chosen plaintext blocks via registration, then splice ciphertext blocks to change false to true.

## Concept

Apply the documented AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Toil33t): Server encrypts JSON session data in AES-ECB mode. Fields like is_admin: false span predictable block boundaries. Construct chosen plaintext blocks via registration, the
- AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

## Tools

python

## Phases

### analysis: Recognize AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

(Toil33t): Server encrypts JSON session data in AES-ECB mode. Fields like is_admin: false span predictable block boundaries. Construct chosen plaintext blocks via registration, then splice ciphertext blocks to change false to true.

### exploitation: AES-ECB Cut-and-Paste Block Manipulation (NDH Quals 2016)

Apply the documented aes-ecb cut-and-paste block manipulation (ndh quals 2016) technique with challenge-specific parameters and inspect the result.

```python
# Align "true" at start of a block using space padding (JSON ignores whitespace)
# Original:  {"username": "AA", "is_admin": false, "email": ""}
# Target:    {"username": "AA", "is_admin":            true, "email": ""}
#                                              ^-- 16-byte block boundary

# Get the "            true" block from:
username = "AAA" + " " * 12 + "true"
# Extract block 2 of the resulting ciphertext

# Get prefix blocks from a short username
# Get suffix block from a padded username
# Concatenate: prefix_blocks + true_block + suffix_block
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#aes-ecb-cut-and-paste-block-manipulation-ndh-quals-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
