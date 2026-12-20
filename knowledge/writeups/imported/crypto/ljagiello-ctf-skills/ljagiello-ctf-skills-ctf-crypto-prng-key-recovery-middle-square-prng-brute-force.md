# CTF Crypto - PRNG & Key Recovery - Middle-Square PRNG Brute Force (UTCTF 2024)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-163D812B960F697C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#middle-square-prng-brute-force-utctf-2024
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(numbers go brrr): Middle-square method with small seed space.

## Concept

Apply the documented Middle-Square PRNG Brute Force (UTCTF 2024) technique when a challenge shows the same pattern.

## Objective

Apply the documented Middle-Square PRNG Brute Force (UTCTF 2024) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (numbers go brrr): Middle-square method with small seed space.
- Middle-Square PRNG Brute Force (UTCTF 2024)

## Tools

python

## Phases

### analysis: Recognize Middle-Square PRNG Brute Force (UTCTF 2024)

(numbers go brrr): Middle-square method with small seed space.

### exploitation: Middle-Square PRNG Brute Force (UTCTF 2024)

Apply the documented middle-square prng brute force (utctf 2024) technique with challenge-specific parameters and inspect the result.

```python
# PRNG: seed = int(str(seed * seed).zfill(12)[3:9])  — 6-digit seed
# Seed source: int(time.time() * 1000) % (10**6) — only 1M possibilities
# AES key: 8 rounds of PRNG, each produces seed % 2^16 as 2-byte fragment

def middle_square_keygen(seed):
    key = b''
    for _ in range(8):
        seed = int(str(seed * seed).zfill(12)[3:9])
        key += (seed % (2**16)).to_bytes(2, 'big')
    return key

# Brute-force: encrypt known plaintext, compare
for seed in range(10**6):
    key = middle_square_keygen(seed)
    if try_decrypt(ciphertext, key):
        print(f"Seed: {seed}")
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#middle-square-prng-brute-force-utctf-2024

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
