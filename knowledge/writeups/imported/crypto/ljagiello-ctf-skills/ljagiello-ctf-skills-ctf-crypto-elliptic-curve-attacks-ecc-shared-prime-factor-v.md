# CTF Crypto - Elliptic Curve Attacks - ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57376E07B28FF73B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecc-shared-prime-factor-via-gcd-asis-ctf-finals-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Multiple ECC public keys generated with a flawed prime generator that filters prime % 3 == 2, reducing the keyspace enough for shared factors to appear.

## Concept

Apply the documented ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Multiple ECC public keys generated with a flawed prime generator that filters prime % 3 == 2, reducing the keyspace enough for shared factors to appear.
- ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016)

Multiple ECC public keys generated with a flawed prime generator that filters prime % 3 == 2, reducing the keyspace enough for shared factors to appear.

### exploitation: ECC Shared Prime Factor via GCD (ASIS CTF Finals 2016)

Apply the documented ecc shared prime factor via gcd (asis ctf finals 2016) technique with challenge-specific parameters and inspect the result.

```python
from math import gcd
from Crypto.Util.number import inverse

# Collect moduli from multiple ECC public keys
moduli = [key.n for key in public_keys]

# Find shared factors via pairwise GCD
for i in range(len(moduli)):
    for j in range(i + 1, len(moduli)):
        g = gcd(moduli[i], moduli[j])
        if 1 < g < moduli[i]:
            p = g
            q = moduli[i] // p
            print(f"Key {i} factored: p={p}, q={q}")
            # Now decrypt using recovered factors
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecc-shared-prime-factor-via-gcd-asis-ctf-finals-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
