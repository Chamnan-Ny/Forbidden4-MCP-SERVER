# CTF Crypto - Classic Ciphers - Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4C15766E90BC2EB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#nihilist-cipher-double-crib-key-recovery-security-fest-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Mission Impossible): Nihilist cipher encrypts via Polybius square lookup + additive numeric key. Each plaintext letter becomes a two-digit Polybius coordinate, then the key's digit stream is added to produce ciphertext digits.

## Concept

Apply the documented Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Mission Impossible): Nihilist cipher encrypts via Polybius square lookup + additive numeric key. Each plaintext letter becomes a two-digit Polybius coordinate, then the key's digi
- Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

## Tools

python

## Phases

### analysis: Recognize Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

(Mission Impossible): Nihilist cipher encrypts via Polybius square lookup + additive numeric key. Each plaintext letter becomes a two-digit Polybius coordinate, then the key's digit stream is added to produce ciphertext digits.

### exploitation: Nihilist Cipher Double-Crib Key Recovery (Security Fest CTF 2018)

Apply the documented nihilist cipher double-crib key recovery (security fest ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
# For each pair of key digits (k1, k2) in 1..9:
#   for each ciphertext two-digit group:
#     plain = ((c1 - k1) % 10, (c2 - k2) % 10)
#     if plain[0] not in 1..5 or plain[1] not in 1..5: reject
#   otherwise test frequency (most common letter => 'e') and look up Polybius
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#nihilist-cipher-double-crib-key-recovery-security-fest-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
