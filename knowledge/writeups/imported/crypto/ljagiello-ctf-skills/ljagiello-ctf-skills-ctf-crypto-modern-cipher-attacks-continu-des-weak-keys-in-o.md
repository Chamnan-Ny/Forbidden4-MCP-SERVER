# CTF Crypto - Modern Cipher Attacks (Continued) - DES Weak Keys in OFB Mode (Boston Key Party 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59621A272B3B6D90`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#des-weak-keys-in-ofb-mode-boston-key-party-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

DES has 4 weak keys where E(E(P,K),K) = P (encryption is self-inverse). In OFB (Output Feedback) mode this causes the keystream to cycle with period 2: even blocks XOR with IV, odd blocks with E(IV,K). Reduces to a 16-byte repeating XOR key.

## Concept

Apply the documented DES Weak Keys in OFB Mode (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented DES Weak Keys in OFB Mode (Boston Key Party 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- DES has 4 weak keys where E(E(P,K),K) = P (encryption is self-inverse). In OFB (Output Feedback) mode this causes the keystream to cycle with period 2: even blocks XOR with IV, odd
- DES Weak Keys in OFB Mode (Boston Key Party 2016)

## Tools

python

## Phases

### analysis: Recognize DES Weak Keys in OFB Mode (Boston Key Party 2016)

DES has 4 weak keys where E(E(P,K),K) = P (encryption is self-inverse). In OFB (Output Feedback) mode this causes the keystream to cycle with period 2: even blocks XOR with IV, odd blocks with E(IV,K). Reduces to a 16-byte repeating XOR key.

### exploitation: DES Weak Keys in OFB Mode (Boston Key Party 2016)

Apply the documented des weak keys in ofb mode (boston key party 2016) technique with challenge-specific parameters and inspect the result.

```python
# DES weak keys: 0x0000000000000000, 0xFFFFFFFFFFFFFFFF,
#                0xE1E1E1E1F0F0F0F0, 0x1E1E1E1E0F0F0F0F
# OFB with weak key: keystream = [IV, E(IV,K), IV, E(IV,K), ...]
# Recovery: try all 4 weak keys; or treat as 16-byte repeating XOR
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#des-weak-keys-in-ofb-mode-boston-key-party-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
