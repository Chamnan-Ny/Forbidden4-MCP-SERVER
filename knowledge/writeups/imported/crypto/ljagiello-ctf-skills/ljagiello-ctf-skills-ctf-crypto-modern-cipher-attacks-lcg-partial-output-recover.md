# CTF Crypto - Modern Cipher Attacks - LCG Partial Output Recovery (0xFun 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72BFA0E95D7E564A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#lcg-partial-output-recovery-0xfun-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Known parameters: If LCG (Linear Congruential Generator) constants (M, A, C) are known and output is state mod N, iterate by N through modulus to find state: Upper bits only (e.g., upper 32 of 64): Brute-force lower 32 bits: Key insight: LCG output truncation (modulo or upper bits only) hides part of the state, but consecutive outputs constrain it. When output is state mod N, iterate candidates by N through the modulus. When only upper bits are visible, brute-force the hidden lower bits and validate against the next output.

## Concept

Apply the documented LCG Partial Output Recovery (0xFun 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented LCG Partial Output Recovery (0xFun 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Known parameters: If LCG (Linear Congruential Generator) constants (M, A, C) are known and output is state mod N, iterate by N through modulus to find state: Upper bits only (e.g.,
- LCG Partial Output Recovery (0xFun 2026)

## Tools

python

## Phases

### analysis: Recognize LCG Partial Output Recovery (0xFun 2026)

Known parameters: If LCG (Linear Congruential Generator) constants (M, A, C) are known and output is state mod N, iterate by N through modulus to find state: Upper bits only (e.g., upper 32 of 64): Brute-force lower 32 bits: Key insight: LCG output truncation (modulo or upper bits only) hides part of the state, but consecutive outputs constrain it. When output is state mod N, iterate candidates by N through the modulus. When only upper bits are visible, brute-force the hidden lower bits and validate against the next output.

### exploitation: LCG Partial Output Recovery (0xFun 2026)

Apply the documented lcg partial output recovery (0xfun 2026) technique with challenge-specific parameters and inspect the result.

```python
# output = state % N, state = (A * prev + C) % M
for candidate in range(output, M, N):
    # Check if candidate is consistent with next output
    next_state = (A * candidate + C) % M
    if next_state % N == next_output:
        print(f"State: {candidate}")
```

### analysis: LCG Partial Output Recovery (0xFun 2026) (implementation 2)

Apply the documented lcg partial output recovery (0xfun 2026) technique with challenge-specific parameters and inspect the result.

```python
for low in range(2**32):
    state = (observed_upper > 32) == next_observed_upper:
        print(f"Full state: {state}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#lcg-partial-output-recovery-0xfun-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
