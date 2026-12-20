# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D3BE4CC5785B49B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#lcg-backward-stepping-via-multiplicative-inverse-pwn-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

After recovering a forward seed, step backward with the modular inverse of the multiplier: prev = a^-1 * (state - c) mod m. For Java: a^-1 = -35320271006875 mod 2^48.

## Concept

Apply the documented LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- After recovering a forward seed, step backward with the modular inverse of the multiplier: prev = a^-1 * (state - c) mod m. For Java: a^-1 = -35320271006875 mod 2^48.
- LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018)

## Tools

python

## Phases

### analysis: Recognize LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018)

After recovering a forward seed, step backward with the modular inverse of the multiplier: prev = a^-1 * (state - c) mod m. For Java: a^-1 = -35320271006875 mod 2^48.

### exploitation: LCG Backward Stepping via Multiplicative Inverse (P.W.N. CTF 2018)

Apply the documented lcg backward stepping via multiplicative inverse (p.w.n. ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
M = 1 << 48
a_inv = pow(25214903917, -1, M)  # Java multiplier inverse
prev_state = (a_inv * (state - 11)) % M
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#lcg-backward-stepping-via-multiplicative-inverse-pwn-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
