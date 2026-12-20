# CTF Crypto - Elliptic Curve Attacks - DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1A7B2EE1267D23A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-key-recovery-via-md5-collision-on-k-generation-confidence-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When DSA nonce k is derived from MD5(prefix + counter), generate MD5 prefix collisions to force two different counter values to produce the same k, enabling the standard nonce-reuse private key recovery.

## Concept

Apply the documented DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- When DSA nonce k is derived from MD5(prefix + counter), generate MD5 prefix collisions to force two different counter values to produce the same k, enabling the standard nonce-reus
- DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017)

When DSA nonce k is derived from MD5(prefix + counter), generate MD5 prefix collisions to force two different counter values to produce the same k, enabling the standard nonce-reuse private key recovery.

### exploitation: DSA Key Recovery via MD5 Collision on k-Generation (CONFidence CTF 2017)

Apply the documented dsa key recovery via md5 collision on k-generation (confidence ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# k = int(MD5("K = {n: " + str(counter) + ...))
# Use fastcoll to find MD5 collision on prefix "K = {n: "
# Two different counter values -> same MD5 -> same k -> nonce reuse

import subprocess
# Generate collision pair
subprocess.run(["fastcoll", "-p", prefix_file, "-o", "col1", "col2"])

# Get two signatures with same k (same r value)
sig1 = sign(msg1, counter1)  # uses MD5(prefix + counter1)
sig2 = sign(msg2, counter2)  # uses MD5(prefix + counter2) = same hash!

from Crypto.Util.number import inverse

# Standard DSA nonce reuse recovery (stdlib pow or Crypto.Util.number.inverse)
k = (hash1 - hash2) * pow(sig1.s - sig2.s, -1, q) % q
private_key =  * k - hash1) * pow(sig1.r, -1, q) % q
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-key-recovery-via-md5-collision-on-k-generation-confidence-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
