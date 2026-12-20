# CTF Crypto - Exotic Algebraic Structures - Icosahedral Symmetry Group Cipher (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92CA2911DF493E80`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#icosahedral-symmetry-group-cipher-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(dodecacrypt): Encryption maps message bytes to face permutations of a dodecahedron. The icosahedral symmetry group has order 120 (the rotation group of a regular dodecahedron/icosahedron), so each "digit" in base-120 encodes one group element as a specific arrangement of 12 face labels.

## Concept

Apply the documented Icosahedral Symmetry Group Cipher (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Icosahedral Symmetry Group Cipher (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (dodecacrypt): Encryption maps message bytes to face permutations of a dodecahedron. The icosahedral symmetry group has order 120 (the rotation group of a regular dodecahedron/icos
- Icosahedral Symmetry Group Cipher (BSidesSF 2026)

## Tools

python

## Phases

### analysis: Recognize Icosahedral Symmetry Group Cipher (BSidesSF 2026)

(dodecacrypt): Encryption maps message bytes to face permutations of a dodecahedron. The icosahedral symmetry group has order 120 (the rotation group of a regular dodecahedron/icosahedron), so each "digit" in base-120 encodes one group element as a specific arrangement of 12 face labels.

### exploitation: Icosahedral Symmetry Group Cipher (BSidesSF 2026)

Apply the documented icosahedral symmetry group cipher (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
import itertools

# Build lookup: probe API with single-digit values
lookup = {}
for digit in range(120):
    # Send digit, capture 6 visible face labels from rendered image
    visible = get_visible_faces(encrypt_single(digit))
    lookup[tuple(visible)] = digit

# Decrypt ciphertext
base120_digits = []
for symbol in ciphertext_symbols:
    visible = get_visible_faces(symbol)
    base120_digits.append(lookup[tuple(visible)])

# Convert base-120 to bytes
value = sum(d * 120**i for i, d in enumerate(reversed(base120_digits)))
plaintext = value.to_bytes((value.bit_length() + 7) // 8, 'big')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto.md#icosahedral-symmetry-group-cipher-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
