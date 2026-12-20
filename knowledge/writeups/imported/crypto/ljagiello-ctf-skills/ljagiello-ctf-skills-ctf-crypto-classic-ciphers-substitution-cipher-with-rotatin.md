# CTF Crypto - Classic Ciphers - Substitution Cipher with Rotating Wheel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6EBCAF6A2BFEE4AD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#substitution-cipher-with-rotating-wheel
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Wheel of Mystery): Physical cipher wheel with inner/outer alphabets.

## Concept

Apply the documented Substitution Cipher with Rotating Wheel technique when a challenge shows the same pattern.

## Objective

Apply the documented Substitution Cipher with Rotating Wheel technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Wheel of Mystery): Physical cipher wheel with inner/outer alphabets.
- Substitution Cipher with Rotating Wheel

## Tools

python

## Phases

### analysis: Recognize Substitution Cipher with Rotating Wheel

(Wheel of Mystery): Physical cipher wheel with inner/outer alphabets.

### exploitation: Substitution Cipher with Rotating Wheel

Apply the documented substitution cipher with rotating wheel technique with challenge-specific parameters and inspect the result.

```python
outer = "ABCDEFGHIJKLMNOPQRSTUVWXYZ{}"
inner = "QNFUVWLEZYXPTKMR}ABJICOSDHG{"  # Given

for rotation in range(len(outer)):
    rotated = inner[rotation:] + inner[:rotation]
    mapping = {outer[i]: rotated[i] for i in range(len(outer))}
    decrypted = ''.join(mapping.get(c, c) for c in ciphertext)
    if decrypted.startswith("<REDACTED_FLAG>"):
        print(decrypted)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#substitution-cipher-with-rotating-wheel

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
