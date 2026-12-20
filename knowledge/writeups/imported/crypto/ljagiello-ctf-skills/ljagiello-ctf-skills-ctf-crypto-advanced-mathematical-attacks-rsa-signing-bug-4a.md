# CTF Crypto - Advanced Mathematical Attacks - RSA Signing Bug

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1472F9A3BDA59E36`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#rsa-signing-bug
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Vulnerability: Using wrong exponent for signing Correct: sign = m^d mod n (private exponent) Bug: sign = m^e mod n (public exponent)

## Concept

Apply the documented RSA Signing Bug technique when a challenge shows the same pattern.

## Objective

Apply the documented RSA Signing Bug technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Vulnerability: Using wrong exponent for signing Correct: sign = m^d mod n (private exponent) Bug: sign = m^e mod n (public exponent)
- RSA Signing Bug

## Tools

python, sympy

## Phases

### analysis: Recognize RSA Signing Bug

Vulnerability: Using wrong exponent for signing Correct: sign = m^d mod n (private exponent) Bug: sign = m^e mod n (public exponent)

### exploitation: RSA Signing Bug

Apply the documented rsa signing bug technique with challenge-specific parameters and inspect the result.

```python
# If signature is m^e mod n, we can "encrypt" to verify
# and compute e-th root to forge signatures
from sympy import integer_nthroot

# For small e (e.g., 3), take e-th root if m^e < n
forged_sig, exact = integer_nthroot(message, e)
if exact:
    print(f"Forged signature: {forged_sig}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#rsa-signing-bug

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
