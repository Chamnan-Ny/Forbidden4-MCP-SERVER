# CTF Crypto - Elliptic Curve Attacks - Ed25519 Torsion Side Channel (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23F216CA4A4CD206`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ed25519-torsion-side-channel-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Curvy Wurvy): Ed25519 signing oracle derives per-user keys as user_key = MASTER_KEY * uid mod l (where l is the Ed25519 subgroup order). Goal: recover MASTER_KEY from oracle queries.

## Concept

Apply the documented Ed25519 Torsion Side Channel (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Ed25519 Torsion Side Channel (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Curvy Wurvy): Ed25519 signing oracle derives per-user keys as user_key = MASTER_KEY * uid mod l (where l is the Ed25519 subgroup order). Goal: recover MASTER_KEY from oracle queri
- Ed25519 Torsion Side Channel (BearCatCTF 2026)

## Tools

python

## Phases

### analysis: Recognize Ed25519 Torsion Side Channel (BearCatCTF 2026)

(Curvy Wurvy): Ed25519 signing oracle derives per-user keys as user_key = MASTER_KEY * uid mod l (where l is the Ed25519 subgroup order). Goal: recover MASTER_KEY from oracle queries.

### exploitation: Ed25519 Torsion Side Channel (BearCatCTF 2026)

Apply the documented ed25519 torsion side channel (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Query sign(uid=3, 2^t) for t = 0..255
# S_t = (MASTER_KEY * 2^t mod l) * P3
# Check: does doubling S_t match S_{t+1}?

bits = []
for t in range(255):
    S_t = query_sign(3, 2**t)
    S_t1 = query_sign(3, 2**(t+1))
    doubled = point_double(S_t)
    # Wrap occurred if doubled.y != S_{t+1}.y (torsion shift)
    bits.append(0 if doubled.y == S_t1.y else 1)

# Reconstruct: MASTER_KEY ≈ l * (0.bit0 bit1 bit2 ...)_binary
# Try all 8 torsion corrections for exact value
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ed25519-torsion-side-channel-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
