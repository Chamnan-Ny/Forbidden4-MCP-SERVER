# CTF Crypto - Classic Diffie-Hellman Attacks - Trivial Generator Values (g = 0, 1, p-1)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0D2394B9E3F9407`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/dh-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#trivial-generator-values-g-0-1-p-1
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server accepts attacker-influenced g or peer public value without validation.

## Concept

Apply the documented Trivial Generator Values (g = 0, 1, p-1) technique when a challenge shows the same pattern.

## Objective

Apply the documented Trivial Generator Values (g = 0, 1, p-1) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server accepts attacker-influenced g or peer public value without validation.
- Trivial Generator Values (g = 0, 1, p-1)

## Tools

python

## Phases

### analysis: Recognize Trivial Generator Values (g = 0, 1, p-1)

Server accepts attacker-influenced g or peer public value without validation.

### exploitation: Trivial Generator Values (g = 0, 1, p-1)

Apply the documented trivial generator values (g = 0, 1, p-1) technique with challenge-specific parameters and inspect the result.

```python
# Probe: send A = p - 1, observe oracle with S = 1 vs S = p - 1
for guess_secret in (1, p - 1):
    key = derive(guess_secret)
    if oracle_accepts(key):
        parity = 0 if guess_secret == 1 else 1
        break  # private exponent mod 2 = parity
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/dh-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#trivial-generator-values-g-0-1-p-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
