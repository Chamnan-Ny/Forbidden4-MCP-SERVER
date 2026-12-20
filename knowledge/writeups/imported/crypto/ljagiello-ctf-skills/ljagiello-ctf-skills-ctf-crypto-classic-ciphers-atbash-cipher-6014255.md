# CTF Crypto - Classic Ciphers - Atbash Cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81C54CCC5C729FA1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#atbash-cipher
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Simple substitution: AZ, BY, CX, etc.

## Concept

Apply the documented Atbash Cipher technique when a challenge shows the same pattern.

## Objective

Apply the documented Atbash Cipher technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Simple substitution: AZ, BY, CX, etc.
- Atbash Cipher

## Tools

python

## Phases

### analysis: Recognize Atbash Cipher

Simple substitution: AZ, BY, CX, etc.

### exploitation: Atbash Cipher

Apply the documented atbash cipher technique with challenge-specific parameters and inspect the result.

```python
def atbash(text):
    return ''.join(
        chr(ord('Z') - (ord(c.upper()) - ord('A'))) if c.isalpha() else c
        for c in text
    )
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#atbash-cipher

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
