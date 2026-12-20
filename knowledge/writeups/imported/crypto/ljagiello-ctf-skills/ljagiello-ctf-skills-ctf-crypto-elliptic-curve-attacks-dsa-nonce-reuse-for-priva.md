# CTF Crypto - Elliptic Curve Attacks - DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0928543983514F0F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-nonce-reuse-for-private-key-recovery-volgactf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Two DSA (Digital Signature Algorithm) signatures sharing the same nonce k (same r value) leak the private key. Identical in principle to ECDSA nonce reuse but uses DSA-specific group parameters.

## Concept

Apply the documented DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Two DSA (Digital Signature Algorithm) signatures sharing the same nonce k (same r value) leak the private key. Identical in principle to ECDSA nonce reuse but uses DSA-specific gro
- DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016)

Two DSA (Digital Signature Algorithm) signatures sharing the same nonce k (same r value) leak the private key. Identical in principle to ECDSA nonce reuse but uses DSA-specific group parameters.

### exploitation: DSA Nonce Reuse for Private Key Recovery (VolgaCTF 2016)

Apply the documented dsa nonce reuse for private key recovery (volgactf 2016) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

# Two signatures (r, s1, H(m1)) and (r, s2, H(m2)) with same r
# pow(..., -1, q) is stdlib; Crypto.Util.number.inverse is fallback
k = ((H_m1 - H_m2) * pow(s1 - s2, -1, q)) % q
x = ((s1 * k - H_m1) * pow(r, -1, q)) % q  # private key
# Then forge signatures for arbitrary messages
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-nonce-reuse-for-private-key-recovery-volgactf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
