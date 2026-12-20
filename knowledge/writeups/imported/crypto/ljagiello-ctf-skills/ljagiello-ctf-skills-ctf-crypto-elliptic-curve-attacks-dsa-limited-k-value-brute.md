# CTF Crypto - Elliptic Curve Attacks - DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CDEFB43D97BAB352`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-limited-k-value-brute-force-asis-ctf-finals-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

DSA implementation generates k from a restricted space (e.g., only 1024 possibilities). Given multiple signatures, brute-force k values and solve for the private key.

## Concept

Apply the documented DSA Limited k-Value Brute Force (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented DSA Limited k-Value Brute Force (ASIS CTF Finals 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- DSA implementation generates k from a restricted space (e.g., only 1024 possibilities). Given multiple signatures, brute-force k values and solve for the private key.
- DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

## Tools

python, radare2, pycryptodome

## Phases

### analysis: Recognize DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

DSA implementation generates k from a restricted space (e.g., only 1024 possibilities). Given multiple signatures, brute-force k values and solve for the private key.

### exploitation: DSA Limited k-Value Brute Force (ASIS CTF Finals 2016)

Apply the documented dsa limited k-value brute force (asis ctf finals 2016) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

def recover_dsa_key(signatures, q, g, p):
    """Recover DSA private key when k has limited possible values"""
    (r1, s1, h1), (r2, s2, h2) = signatures[0], signatures[1]

    # From DSA: s = k^-1 * (h + x*r) mod q, so x*r = k*s - h and
    # x = (k*s - h) * r^-1 mod q -- per signature, no linear system needed.
    for k1 in range(1, 1024):
        # Verify: r1 == (g^k1 mod p) mod q -- only depends on k1, so hoist it
        # out of the inner loop instead of re-running a modexp per (k1, k2).
        if pow(g, k1, p) % q != r1:
            continue
        x = ((k1 * s1 - h1) * pow(r1, -1, q)) % q  # stdlib pow; inverse() fallback
        # Confirm against the second signature before returning
        k2 = (h2 + x * r2) * pow(s2, -1, q) % q
        if pow(g, k2, p) % q == r2:
            return x
    return None
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#dsa-limited-k-value-brute-force-asis-ctf-finals-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
