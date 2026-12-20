# CTF Crypto - Elliptic Curve Attacks - Ed25519 Same-Nonce Key Recovery (hxp 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C20E982CF96DA169`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ed25519-same-nonce-key-recovery-hxp-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

An Ed25519 signer reuses the same private-key scalar with deterministic nonce derivation, but the public key changes between signatures (fault injection or swapped key material). Two signatures (R1, S1, h1) and (R2, S2, h2) share a, so a = (S1 - S2) * inverse(h1 - h2) mod L.

## Concept

Apply the documented Ed25519 Same-Nonce Key Recovery (hxp 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Ed25519 Same-Nonce Key Recovery (hxp 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- An Ed25519 signer reuses the same private-key scalar with deterministic nonce derivation, but the public key changes between signatures (fault injection or swapped key material). T
- Ed25519 Same-Nonce Key Recovery (hxp 2018)

## Tools

python, radare2, pycryptodome

## Phases

### analysis: Recognize Ed25519 Same-Nonce Key Recovery (hxp 2018)

An Ed25519 signer reuses the same private-key scalar with deterministic nonce derivation, but the public key changes between signatures (fault injection or swapped key material). Two signatures (R1, S1, h1) and (R2, S2, h2) share a, so a = (S1 - S2) * inverse(h1 - h2) mod L.

### exploitation: Ed25519 Same-Nonce Key Recovery (hxp 2018)

Apply the documented ed25519 same-nonce key recovery (hxp 2018) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

L = 2**252 + 27742317777372353535851937790883648493
# pow(..., -1, L) is stdlib; Crypto.Util.number.inverse is fallback
a = (S1 - S2) * pow(h1 - h2, -1, L) % L   # recovered scalar
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ed25519-same-nonce-key-recovery-hxp-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
