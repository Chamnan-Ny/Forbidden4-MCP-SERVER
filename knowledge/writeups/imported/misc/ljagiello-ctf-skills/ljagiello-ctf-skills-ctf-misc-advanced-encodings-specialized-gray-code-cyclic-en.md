# CTF Misc - Advanced Encodings & Specialized Formats - Gray Code Cyclic Encoding (EHAX 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2908D3948EDEC8FD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#gray-code-cyclic-encoding-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(#808080): Web interface with a circular wheel (5 concentric circles = 5 bits, 32 positions). Must fill in a valid Gray code sequence where consecutive values differ by exactly one bit.

## Concept

Apply the documented Gray Code Cyclic Encoding (EHAX 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Gray Code Cyclic Encoding (EHAX 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (#808080): Web interface with a circular wheel (5 concentric circles = 5 bits, 32 positions). Must fill in a valid Gray code sequence where consecutive values differ by exactly one
- Gray Code Cyclic Encoding (EHAX 2026)

## Tools

python

## Phases

### analysis: Recognize Gray Code Cyclic Encoding (EHAX 2026)

(#808080): Web interface with a circular wheel (5 concentric circles = 5 bits, 32 positions). Must fill in a valid Gray code sequence where consecutive values differ by exactly one bit.

### exploitation: Gray Code Cyclic Encoding (EHAX 2026)

Apply the documented gray code cyclic encoding (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
# Generate N-bit Gray code sequence
def gray_code(n_bits):
    return [i ^ (i >> 1) for i in range(1 << n_bits)]

# 5-bit Gray code: 32 values
seq = gray_code(5)
# [0, 1, 3, 2, 6, 7, 5, 4, 12, 13, 15, 14, 10, 11, 9, 8, ...]

# Rotate sequence by k positions (cyclic property)
def rotate(seq, k):
    return seq[k:] + seq[:k]

# If decoded output is ROT-N shifted, rotate the Gray code start by N positions
rotated = rotate(seq, 4)  # Shift start by 4
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#gray-code-cyclic-encoding-ehax-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
