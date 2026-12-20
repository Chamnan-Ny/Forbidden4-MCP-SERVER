# CTF Crypto - Modern Cipher Attacks (Part 3) - Three-Round XOR Protocol Key Cancellation (HITB 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C5EA49389AD4575`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#three-round-xor-protocol-key-cancellation-hitb-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A custom protocol performs a three-message XOR key exchange: 1. Client sends c1 = msg XOR clientKey 2. Server responds c2 = c1 XOR serverKey 3. Client sends c3 = c2 XOR clientKey

## Concept

Apply the documented Three-Round XOR Protocol Key Cancellation (HITB 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Three-Round XOR Protocol Key Cancellation (HITB 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A custom protocol performs a three-message XOR key exchange: 1. Client sends c1 = msg XOR clientKey 2. Server responds c2 = c1 XOR serverKey 3. Client sends c3 = c2 XOR clientKey
- Three-Round XOR Protocol Key Cancellation (HITB 2017)

## Tools

python

## Phases

### analysis: Recognize Three-Round XOR Protocol Key Cancellation (HITB 2017)

A custom protocol performs a three-message XOR key exchange: 1. Client sends c1 = msg XOR clientKey 2. Server responds c2 = c1 XOR serverKey 3. Client sends c3 = c2 XOR clientKey

### exploitation: Three-Round XOR Protocol Key Cancellation (HITB 2017)

Apply the documented three-round xor protocol key cancellation (hitb 2017) technique with challenge-specific parameters and inspect the result.

```python
# c1 = msg ^ clientKey
# c2 = msg ^ clientKey ^ serverKey
# c3 = msg ^ serverKey
# c1 ^ c2 ^ c3 = msg ^ clientKey ^ msg ^ clientKey ^ serverKey ^ msg ^ serverKey
#              = msg   (all keys cancel via XOR)
plaintext = bytes(a ^ b ^ c for a, b, c in zip(c1, c2, c3))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#three-round-xor-protocol-key-cancellation-hitb-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
