# NSA Backdoor picoCTF 2022 Solution - picoctf 2022 nsa backdoor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFC41AF0B099744F`
> Repository: url/picoctfsolutions-com-b253cbcc4d
> Original path: https://picoctfsolutions.com/picoctf-2022-nsa-backdoor
> Source: https://picoctfsolutions.com/picoctf-2022-nsa-backdoor
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The challenge references David Wong's paper on backdooring Diffie-Hellman. The key generator builds a composite modulus n out of deliberately weak (Pollard p-1 smooth) primes, the same engine as the picoMini "very-smooth" challenge. But instead of encrypting the flag as flag^e mod n (RSA), it computes c = 3^flag mod n - a discrete logarithm problem.

## Concept

The challenge references David Wong's paper on backdooring Diffie-Hellman. The key generator builds a composite modulus n out of deliberately weak (Pollard p-1 smooth) primes, the same engine as the picoMini "very-smooth" challenge. But instead of encrypting the flag as flag^e mod n (RSA), it computes c = 3^flag mod n - a discrete logarithm problem.

## Objective

Apply the documented picoctf 2022 nsa backdoor technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The challenge references David Wong's paper on backdooring Diffie-Hellman. The key generator builds a composite modulus n out of deliberately weak (Pollard p-1 smooth) primes, the
- picoctf 2022 nsa backdoor

## Tools

sage

## Phases

### analysis: Recognize picoctf 2022 nsa backdoor

The challenge references David Wong's paper on backdooring Diffie-Hellman. The key generator builds a composite modulus n out of deliberately weak (Pollard p-1 smooth) primes, the same engine as the picoMini "very-smooth" challenge. But instead of encrypting the flag as flag^e mod n (RSA), it computes c = 3^flag mod n - a discrete logarithm problem.

### exploitation: picoctf 2022 nsa backdoor

Apply the documented picoctf 2022 nsa backdoor technique with challenge-specific parameters and inspect the result.

```bash
cat
 gen.py
```

## Source

- Repository: `url/picoctfsolutions-com-b253cbcc4d`
- Path: `https://picoctfsolutions.com/picoctf-2022-nsa-backdoor`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-nsa-backdoor

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
