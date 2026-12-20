# CTF Crypto - Elliptic Curve Attacks - ECDSA Nonce Reuse (BearCatCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57731C04CDC9EC6C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecdsa-nonce-reuse-bearcatctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Chatroom): ECDSA signatures on secp256k1 with constant nonce k. When two signatures share the same r value, the nonce and private key are recoverable.

## Concept

Apply the documented ECDSA Nonce Reuse (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented ECDSA Nonce Reuse (BearCatCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Chatroom): ECDSA signatures on secp256k1 with constant nonce k. When two signatures share the same r value, the nonce and private key are recoverable.
- ECDSA Nonce Reuse (BearCatCTF 2026)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize ECDSA Nonce Reuse (BearCatCTF 2026)

(Chatroom): ECDSA signatures on secp256k1 with constant nonce k. When two signatures share the same r value, the nonce and private key are recoverable.

### exploitation: ECDSA Nonce Reuse (BearCatCTF 2026)

Apply the documented ecdsa nonce reuse (bearcatctf 2026) technique with challenge-specific parameters and inspect the result.

```python
from hashlib import sha256
from Crypto.Util.number import inverse

# Two signatures (r, s1) and (r, s2) with same r → same nonce k
h1 = int(sha256(msg1).hexdigest(), 16)
h2 = int(sha256(msg2).hexdigest(), 16)
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141  # secp256k1 order

# pow(a, -1, n) is stdlib Python 3.8+; Crypto.Util.number.inverse is fallback
k = ((h1 - h2) * pow(s1 - s2, -1, n)) % n
d = ((s1 * k - h1) * pow(r, -1, n)) % n  # private key
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecdsa-nonce-reuse-bearcatctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
