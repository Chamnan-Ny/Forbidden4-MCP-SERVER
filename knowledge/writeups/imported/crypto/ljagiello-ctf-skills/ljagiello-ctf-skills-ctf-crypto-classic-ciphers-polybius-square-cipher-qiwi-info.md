# CTF Crypto - Classic Ciphers - Polybius Square Cipher (Qiwi-Infosec 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1232AA20A0B26534`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#polybius-square-cipher-qiwi-infosec-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

5x5 grid cipher where each letter maps to a two-digit coordinate (row, column). I/J typically share a cell.

## Concept

Apply the documented Polybius Square Cipher (Qiwi-Infosec 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Polybius Square Cipher (Qiwi-Infosec 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 5x5 grid cipher where each letter maps to a two-digit coordinate (row, column). I/J typically share a cell.
- Polybius Square Cipher (Qiwi-Infosec 2016)

## Tools

python

## Phases

### analysis: Recognize Polybius Square Cipher (Qiwi-Infosec 2016)

5x5 grid cipher where each letter maps to a two-digit coordinate (row, column). I/J typically share a cell.

### exploitation: Polybius Square Cipher (Qiwi-Infosec 2016)

Apply the documented polybius square cipher (qiwi-infosec 2016) technique with challenge-specific parameters and inspect the result.

```python
import string

def polybius_decrypt(ciphertext, key="ABCDEFGHIKLMNOPQRSTUVWXYZ"):
    """Decrypt Polybius square cipher (pairs of digits 1-5)"""
    grid = {}
    for i, ch in enumerate(key):
        row, col = i // 5 + 1, i % 5 + 1
        grid[(row, col)] = ch

    digits = [int(d) for d in ciphertext if d.isdigit()]
    plaintext = ""
    for i in range(0, len(digits), 2):
        plaintext += grid.get((digits[i], digits[i+1]), '?')
    return plaintext

# Example: "5211251521531412" -> pairs (5,2)(1,1)(2,5)(1,5)(2,1)(5,3)(1,4)(1,2)
print(polybius_decrypt("5211251521531412"))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#polybius-square-cipher-qiwi-infosec-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
