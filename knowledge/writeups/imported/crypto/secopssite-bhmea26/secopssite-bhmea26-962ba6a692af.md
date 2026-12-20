# Reduce, Reuse, Recycle -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46F2617601FE585C`
> Repository: secopssite/BHMEA26
> Original path: crypto/reduce-reuse-recycle.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/reduce-reuse-recycle.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** hard

## Description

The title is the exploit map: the service reuses an AES-GCM key/nonce and recycles an auth tag. Two classic GCM misuses chained together — recover the GCM key + nonce from truncated-tag analysis, then length-extend the invite token to unlock the flag.

## Concept

The title is the exploit map: the service reuses an AES-GCM key/nonce and recycles an auth tag. Two classic GCM misuses chained together — recover the GCM key + nonce from truncated-tag analysis, then length-extend the invite token to unlock the flag.

## Objective

Reproduce the documented solution for Reduce, Reuse, Recycle -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip; pip3 install pwntools pycryptodome galois; pip3 install hashpumpy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Recover H, then key/nonce (with FULL verification)
- Official detail (from the author writeup)

## Tools

netcat, python, pwntools

## Phases

### exploitation: 2. Recover H, then key/nonce (with FULL verification)

Two ciphertext/tag pairs under one (key,nonce) give a GF(2^128) polynomial in H; solve it, derive the AES-GCM key/nonce. Critical gotcha (cost us a round): don't accept the first H candidate that passes a cheap 8-bit self-consistency check — it's wrong ~1×/round. Verify every candidate by fully re-encrypting a known message and comparing the *complete* reconstructed tags. With full verification it's deterministic (25/25 in testing).

```python
import galois
GF = galois.GF(2**128)   # build GHASH polynomial from two samples, solve for H, verify
```

### analysis: Official detail (from the author writeup)

Choosing plaintext lengths 47-50 constrains the unknowns in the GHASH equations and recovers the first key's hash subkey H; the reconstructed full tags then provide the value needed for the nonce query handled by the second (alternating) key.

**Expected:** Fault            : identical nonce reused across ALTERNATING keys
Leak             : alternating authentication-tag nibbles
Chosen UTF-8 lens: 47, 48, 49, 50   (constrain the GHASH unknowns)
Recovery         : GF(2) equations -> GHASH H (first key) -> full tags -> nonce value

## Source

- Repository: `secopssite/BHMEA26`
- Path: `crypto/reduce-reuse-recycle.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/crypto/reduce-reuse-recycle.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
