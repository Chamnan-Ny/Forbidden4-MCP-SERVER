# CTF Crypto - Exotic Algebraic Structures (Part 2) - Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E37AB4AA9F49A76D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#homomorphic-encryption-oracle-bit-extraction-tokyo-westerns-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

An encryption oracle has homomorphic properties — you can add 1 to the plaintext by performing a known operation on the ciphertext. Extract bits from an unknown plaintext by observing how the ciphertext changes as the plaintext value crosses power-of-2 boundaries.

## Concept

Apply the documented Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- An encryption oracle has homomorphic properties — you can add 1 to the plaintext by performing a known operation on the ciphertext. Extract bits from an unknown plaintext by observ
- Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017)

## Tools

python

## Phases

### analysis: Recognize Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017)

An encryption oracle has homomorphic properties — you can add 1 to the plaintext by performing a known operation on the ciphertext. Extract bits from an unknown plaintext by observing how the ciphertext changes as the plaintext value crosses power-of-2 boundaries.

### exploitation: Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017)

Apply the documented homomorphic encryption oracle bit-extraction (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

```python
# Increment plaintext by 1 repeatedly via homomorphic add-1
# Detect when bit N overflows: ciphertext "wraps" at value 2^N
ct = target_ciphertext
for bit_pos in range(num_bits):
    threshold = 2 ** bit_pos
    # Add 1 repeatedly until bit flips
    increments = 0
    prev_ct = ct
    while True:
        ct = homomorphic_add_one(ct)
        increments += 1
        if bit_has_flipped(ct, prev_ct, bit_pos):
            low_bits = (threshold - increments) % threshold
            break
```

### analysis: Homomorphic Encryption Oracle Bit-Extraction (Tokyo Westerns 2017) (implementation 2)

Apply the documented homomorphic encryption oracle bit-extraction (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

```python
# Subtract recovered low bits to make value even
even_ct = homomorphic_subtract(target_ct, low_bits)
# Repeatedly divide by 2 and observe the resulting high bits
for i in range(high_bit_count):
    even_ct = homomorphic_halve(even_ct)
    high_bits = (high_bits << 1) | observe_lsb(even_ct)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#homomorphic-encryption-oracle-bit-extraction-tokyo-westerns-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
