# CTF Crypto - Modern Cipher Attacks (Continued) - GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AFD1CD59336FB2E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#ghash-key-recovery-over-prime-modulus-nullcon-hackim-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(GenuineCounterMode): A custom GCM-like scheme computes tag = c + sum(b_i * H^(i+1)) mod n where n is a 128-bit prime (not GF(2^128)). The 12-byte nonce has 10 bytes fixed from the session ID plus 2 random bytes, so nonce collisions arrive in roughly 256 encryption queries (birthday bound). With two colliding nonces, the equations for tag1 and tag2 share the same c = E_K(nonce || counter), so subtracting eliminates c and leaves a linear equation in H modulo prime n — solvable by a single modular inverse, not GF(2^128) polynomial factoring.

## Concept

Apply the documented GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (GenuineCounterMode): A custom GCM-like scheme computes tag = c + sum(b_i * H^(i+1)) mod n where n is a 128-bit prime (not GF(2^128)). The 12-byte nonce has 10 bytes fixed from the
- GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019)

(GenuineCounterMode): A custom GCM-like scheme computes tag = c + sum(b_i * H^(i+1)) mod n where n is a 128-bit prime (not GF(2^128)). The 12-byte nonce has 10 bytes fixed from the session ID plus 2 random bytes, so nonce collisions arrive in roughly 256 encryption queries (birthday bound). With two colliding nonces, the equations for tag1 and tag2 share the same c = E_K(nonce || counter), so subtracting eliminates c and leaves a linear equation in H modulo prime n — solvable by a single modular inverse, not GF(2^128) polynomial factoring.

### exploitation: GHASH Key Recovery over Prime Modulus (nullcon HackIM 2019)

Apply the documented ghash key recovery over prime modulus (nullcon hackim 2019) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import bytes_to_long, long_to_bytes, inverse

n = 327989969870981036659934487747327553919  # prime modulus (not GF(2^128))

# 1. Request encryptions with single-block messages until two share a nonce
# 2. With colliding (nonce, ct1, tag1) and (nonce, ct2, tag2):
m1 = bytes_to_long(ct1)  # single 16-byte block
m2 = bytes_to_long(ct2)
t1 = bytes_to_long(tag1)
t2 = bytes_to_long(tag2)
H = ((t1 - t2) * inverse(m1 - m2, n)) % n

# 3. Forge: encrypt "may i please have the galf", flip CTR bytes to 'flag'
#    then recompute tag using recovered H and c = tag - sum(b_i * H^(i+1))
c0 = (t1 - sum(bytes_to_long(b) * pow(H, i + 1, n) for i, b in enumerate(blocks1))) % n
forged_tag = (c0 + sum(bytes_to_long(b) * pow(H, i + 1, n) for i, b in enumerate(forged_blocks))) % n
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#ghash-key-recovery-over-prime-modulus-nullcon-hackim-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
