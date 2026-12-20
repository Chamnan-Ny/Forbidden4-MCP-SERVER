# CTF Crypto - Classic Diffie-Hellman Attacks - Triage: Is This Classic DH?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7858453BAD6D8CFB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/dh-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#triage-is-this-classic-dh
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Parameters p (large prime), g (generator), public values A = g^a, B = g^b, shared secret S = g^(ab). Key derivation is usually SHA256(S) or MD5(S) truncated to AES key; oracle is MAC/encrypt/decrypt success. Check in order: (1) trivial g, (2) p-1 smooth, (3) static key + composite p-1 with small factors.

## Concept

Apply the documented Triage: Is This Classic DH? technique when a challenge shows the same pattern.

## Objective

Apply the documented Triage: Is This Classic DH? technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Parameters p (large prime), g (generator), public values A = g^a, B = g^b, shared secret S = g^(ab). Key derivation is usually SHA256(S) or MD5(S) truncated to AES key; oracle is M
- Triage: Is This Classic DH?

## Tools

python, sympy

## Phases

### analysis: Recognize Triage: Is This Classic DH?

Parameters p (large prime), g (generator), public values A = g^a, B = g^b, shared secret S = g^(ab). Key derivation is usually SHA256(S) or MD5(S) truncated to AES key; oracle is MAC/encrypt/decrypt success. Check in order: (1) trivial g, (2) p-1 smooth, (3) static key + composite p-1 with small factors.

### exploitation: Triage: Is This Classic DH?

Apply the documented triage: is this classic dh? technique with challenge-specific parameters and inspect the result.

```python
from sympy import factorint
fac = factorint(p - 1)
print(fac)  # smooth (all  Pohlig-Hellman; else look for small-factor subgroup confinement
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/dh-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/dh-attacks.md#triage-is-this-classic-dh

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
