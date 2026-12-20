# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82A90C93506BA585`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#java-lcg-seed-meet-in-the-middle-via-partial-modulo-pwn-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Java Random outputs are only visible mod 62 (e.g., characters in a password). Full 48-bit seed search is infeasible, but partial output still leaks the LSB (output mod 2) and the high bits can be recovered independently because Java's LCG takes (seed*a + c) >> 16. Split into 2^18 low-bit search and 2^30 high-bit search.

## Concept

Apply the documented Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Java Random outputs are only visible mod 62 (e.g., characters in a password). Full 48-bit seed search is infeasible, but partial output still leaks the LSB (output mod 2) and the h
- Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018)

## Tools

python

## Phases

### analysis: Recognize Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018)

Java Random outputs are only visible mod 62 (e.g., characters in a password). Full 48-bit seed search is infeasible, but partial output still leaks the LSB (output mod 2) and the high bits can be recovered independently because Java's LCG takes (seed*a + c) >> 16. Split into 2^18 low-bit search and 2^30 high-bit search.

### exploitation: Java LCG Seed Meet-in-the-Middle via Partial Modulo (P.W.N. CTF 2018)

Apply the documented java lcg seed meet-in-the-middle via partial modulo (p.w.n. ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
# Phase 1: enumerate 2^18 low-18-bit candidates whose nextInt(62) parities match known chars
for low in range(1 << 18):
    if simulate(low)[: K] == known_prefix: candidates.append(low)

# Phase 2: extend each candidate to 48 bits, matching next outputs
for low in candidates:
    for high in range(1 << 30):
        seed = (high << 18) | low
        if simulate(seed) == full_known: return seed
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#java-lcg-seed-meet-in-the-middle-via-partial-modulo-pwn-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
