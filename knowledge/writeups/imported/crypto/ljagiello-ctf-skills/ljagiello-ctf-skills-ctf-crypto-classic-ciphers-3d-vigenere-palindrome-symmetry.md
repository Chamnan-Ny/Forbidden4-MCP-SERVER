# CTF Crypto - Classic Ciphers - 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79999367CDA9E509`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#3d-vigenere-palindrome-symmetry-key-recovery-seccon-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When k2 = reverse(k1) in a 3D Vigenere cipher, the encryption depends only on k1[i] + k1[key_len-1-i] (symmetric sums). Only half the key needs recovery:

## Concept

Apply the documented 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When k2 = reverse(k1) in a 3D Vigenere cipher, the encryption depends only on k1[i] + k1[key_len-1-i] (symmetric sums). Only half the key needs recovery:
- 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017)

## Tools

python

## Phases

### analysis: Recognize 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017)

When k2 = reverse(k1) in a 3D Vigenere cipher, the encryption depends only on k1[i] + k1[key_len-1-i] (symmetric sums). Only half the key needs recovery:

### exploitation: 3D Vigenere Palindrome Symmetry Key Recovery (SECCON 2017)

Apply the documented 3d vigenere palindrome symmetry key recovery (seccon 2017) technique with challenge-specific parameters and inspect the result.

```python
# Encryption: ct[i] = table[k1[i%kl]][k2[i%kl]][pt[i]]
# With k2 = reverse(k1): ct[i] depends on k1[i%kl] + k1[(kl-1-i)%kl]
# Known-plaintext with flag prefix recovers kl/2 sum values
# Then brute-force one half of the key (the sums constrain the other)
for c1 in range(len(s)):
    for c2 in range(len(s)):
        if (c1 + c2) % len(s) == known_sum:
            # test this key pair
            pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#3d-vigenere-palindrome-symmetry-key-recovery-seccon-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
