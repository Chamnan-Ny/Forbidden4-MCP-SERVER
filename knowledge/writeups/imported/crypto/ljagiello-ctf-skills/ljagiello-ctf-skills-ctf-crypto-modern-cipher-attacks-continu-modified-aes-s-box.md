# CTF Crypto - Modern Cipher Attacks (Continued) - Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A072ABFD07778C39`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#modified-aes-s-box-brute-force-recovery-h4ckit-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

AES implementation with a custom S-Box created by swapping 3 elements of the standard S-Box. Brute-force all C(256,3) * 2 = 5,527,040 possible permutations.

## Concept

Apply the documented Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- AES implementation with a custom S-Box created by swapping 3 elements of the standard S-Box. Brute-force all C(256,3) * 2 = 5,527,040 possible permutations.
- Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016)

## Tools

openssl

## Phases

### analysis: Recognize Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016)

AES implementation with a custom S-Box created by swapping 3 elements of the standard S-Box. Brute-force all C(256,3) * 2 = 5,527,040 possible permutations.

### exploitation: Modified AES S-Box Brute-Force Recovery (H4ckIT CTF 2016)

Apply the documented modified aes s-box brute-force recovery (h4ckit ctf 2016) technique with challenge-specific parameters and inspect the result.

```cpp
// Three elements swapped from standard AES S-Box
// Total permutations: C(256,3) * 2 = ~5.5 million (feasible to brute-force)
#include 

void bruteforce_sbox(uint8_t ciphertext[], uint8_t key[], int ct_len) {
    uint8_t standard_sbox[256]; // standard AES S-Box
    // Try all 3-element swaps
    for (int i = 0; i < 256; i++)
        for (int j = i+1; j < 256; j++)
            for (int k = j+1; k < 256; k++) {
                // Swap pairs: (i,j), (i,k), (j,k)
                uint8_t sbox[256];
                memcpy(sbox, standard_sbox, 256);
                swap(sbox[i], sbox[j]); // try each 2-element swap from the triple
                // Decrypt and check for valid plaintext
                if (try_decrypt_with_sbox(sbox, ciphertext, key, ct_len))
                    return; // found it
            }
}
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#modified-aes-s-box-brute-force-recovery-h4ckit-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
