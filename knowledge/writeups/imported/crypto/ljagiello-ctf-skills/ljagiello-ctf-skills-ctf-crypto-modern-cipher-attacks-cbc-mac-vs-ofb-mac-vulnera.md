# CTF Crypto - Modern Cipher Attacks - CBC-MAC vs OFB-MAC Vulnerability

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-189856D6671D1E75`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#cbc-mac-vs-ofb-mac-vulnerability
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

OFB mode creates a keystream that can be XORed for signature forgery.

## Concept

Apply the documented CBC-MAC vs OFB-MAC Vulnerability technique when a challenge shows the same pattern.

## Objective

Apply the documented CBC-MAC vs OFB-MAC Vulnerability technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- OFB mode creates a keystream that can be XORed for signature forgery.
- CBC-MAC vs OFB-MAC Vulnerability

## Phases

### analysis: Recognize CBC-MAC vs OFB-MAC Vulnerability

OFB mode creates a keystream that can be XORed for signature forgery.

### exploitation: CBC-MAC vs OFB-MAC Vulnerability

Apply the documented cbc-mac vs ofb-mac vulnerability technique with challenge-specific parameters and inspect the result.

**Expected:** new_sig = known_sig XOR block2_of_P1 XOR block2_of_P2

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#cbc-mac-vs-ofb-mac-vulnerability

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
