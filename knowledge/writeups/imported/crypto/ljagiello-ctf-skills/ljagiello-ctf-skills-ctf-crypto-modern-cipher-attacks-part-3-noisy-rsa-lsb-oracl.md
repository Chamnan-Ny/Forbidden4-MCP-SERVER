# CTF Crypto - Modern Cipher Attacks (Part 3) - Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA5C20EC32FA1D3D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#noisy-rsa-lsb-oracle-with-post-hoc-error-correction-sharifctf-7-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Extension of the RSA LSB oracle binary search when the oracle occasionally returns incorrect results. Run the standard LSB oracle attack, then inspect decoded bytes. Non-ASCII or unexpected charset values indicate an oracle error within the last ~8 bits. Try single bit-flips at nearby oracle positions; the correct flip fixes the entire remaining decryption.

## Concept

Apply the documented Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Extension of the RSA LSB oracle binary search when the oracle occasionally returns incorrect results. Run the standard LSB oracle attack, then inspect decoded bytes. Non-ASCII or u
- Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

## Tools

python

## Phases

### analysis: Recognize Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

Extension of the RSA LSB oracle binary search when the oracle occasionally returns incorrect results. Run the standard LSB oracle attack, then inspect decoded bytes. Non-ASCII or unexpected charset values indicate an oracle error within the last ~8 bits. Try single bit-flips at nearby oracle positions; the correct flip fixes the entire remaining decryption.

### exploitation: Noisy RSA LSB Oracle with Post-Hoc Error Correction (SharifCTF 7 2016)

Apply the documented noisy rsa lsb oracle with post-hoc error correction (sharifctf 7 2016) technique with challenge-specific parameters and inspect the result.

```python
def lsb_oracle_attack(ciphertext, e, n, oracle_fn, flips=None):
    """Recover plaintext from RSA LSB oracle, with optional error correction."""
    flips = flips or []
    lower, upper = 0, n
    mult = 1
    for i in range(n.bit_length()):
        ciphertext = (ciphertext * pow(2, e, n)) % n
        result = oracle_fn(ciphertext)
        if i in flips:
            result = not result  # correct known oracle error
        mid = (lower + upper) // 2
        if result == 0:
            upper = mid
        else:
            lower = mid
    return lower
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#noisy-rsa-lsb-oracle-with-post-hoc-error-correction-sharifctf-7-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
