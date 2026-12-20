# CTF Crypto - Modern Cipher Attacks - AES-CTR Constant Counter / Repeating Keystream (SHA2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-044C5C33ED4956CD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-ctr-constant-counter-repeating-keystream-sha2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When an AES-CTR implementation uses counter=lambda: secret (a constant function), the counter never increments. AES-CTR with a fixed counter produces the same 16-byte block on every call — equivalent to Vigenère cipher at the byte level with a 16-byte repeating key.

## Concept

Apply the documented AES-CTR Constant Counter / Repeating Keystream (SHA2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented AES-CTR Constant Counter / Repeating Keystream (SHA2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When an AES-CTR implementation uses counter=lambda: secret (a constant function), the counter never increments. AES-CTR with a fixed counter produces the same 16-byte block on ever
- AES-CTR Constant Counter / Repeating Keystream (SHA2017)

## Tools

python, file

## Phases

### analysis: Recognize AES-CTR Constant Counter / Repeating Keystream (SHA2017)

When an AES-CTR implementation uses counter=lambda: secret (a constant function), the counter never increments. AES-CTR with a fixed counter produces the same 16-byte block on every call — equivalent to Vigenère cipher at the byte level with a 16-byte repeating key.

### exploitation: AES-CTR Constant Counter / Repeating Keystream (SHA2017)

Apply the documented aes-ctr constant counter / repeating keystream (sha2017) technique with challenge-specific parameters and inspect the result.

```python
# Constant counter makes CTR equivalent to repeating-key XOR
key_byte = ciphertext_byte ^ known_plaintext_byte
# Apply recovered key bytes across all 16-byte-aligned blocks
for i, ct_byte in enumerate(ciphertext):
    plaintext_byte = ct_byte ^ keystream[i % 16]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#aes-ctr-constant-counter-repeating-keystream-sha2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
