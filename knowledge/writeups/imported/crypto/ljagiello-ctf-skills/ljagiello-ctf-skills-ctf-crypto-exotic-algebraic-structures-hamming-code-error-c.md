# CTF Crypto - Exotic Algebraic Structures - Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82A14B27BC6D33B8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#hamming-code-error-correction-with-helical-interleaving-sharif-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Extract bits diagonally from the interleaved matrix 3. Apply Hamming parity check: Multiply codeword by parity check matrix H to detect/correct errors

## Concept

Apply the documented Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Extract bits diagonally from the interleaved matrix 3. Apply Hamming parity check: Multiply codeword by parity check matrix H to detect/correct errors
- Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016)

## Tools

python, numpy

## Phases

### analysis: Recognize Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016)

Extract bits diagonally from the interleaved matrix 3. Apply Hamming parity check: Multiply codeword by parity check matrix H to detect/correct errors

### exploitation: Hamming Code Error Correction with Helical Interleaving (Sharif CTF 2016)

Apply the documented hamming code error correction with helical interleaving (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
import numpy as np

def check_hamming(codeword, H):
    """Syndrome = H * c^T; zero syndrome means valid codeword"""
    syndrome = np.dot(H, codeword) % 2
    return np.all(syndrome == 0)

# Brute-force dimensions
for w in range(1, 31):
    for h in range(1, 31):
        # Reshape data into w x h matrix
        matrix = data[:w*h].reshape(h, w)
        # Read diagonals (helical scan)
        bits = read_helical(matrix)
        # Check if bits form valid Hamming codewords
        if validate_hamming_stream(bits, H):
            print(f"Dimensions: {w}x{h}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#hamming-code-error-correction-with-helical-interleaving-sharif-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
