# CTF Crypto - Exotic Algebraic Structures (Part 2) - ElGamal Trivial DLP When B = p-1 (Hack.lu 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-351EB90D7980C85F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#elgamal-trivial-dlp-when-b-p-1-hacklu-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ElGamal public key B = g^key mod p. If B + 1 == p, then B = p-1 = -1 mod p. By Euler's criterion, g^((p-1)/2) ≡ -1 (mod p) for any primitive root g. Therefore g^key ≡ g^((p-1)/2) (mod p), so key = (p-1)/2 directly. No DLP algorithm needed.

## Concept

Apply the documented ElGamal Trivial DLP When B = p-1 (Hack.lu 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented ElGamal Trivial DLP When B = p-1 (Hack.lu 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- ElGamal public key B = g^key mod p. If B + 1 == p, then B = p-1 = -1 mod p. By Euler's criterion, g^((p-1)/2) ≡ -1 (mod p) for any primitive root g. Therefore g^key ≡ g^((p-1)/2) (
- ElGamal Trivial DLP When B = p-1 (Hack.lu 2017)

## Tools

python

## Phases

### analysis: Recognize ElGamal Trivial DLP When B = p-1 (Hack.lu 2017)

ElGamal public key B = g^key mod p. If B + 1 == p, then B = p-1 = -1 mod p. By Euler's criterion, g^((p-1)/2) ≡ -1 (mod p) for any primitive root g. Therefore g^key ≡ g^((p-1)/2) (mod p), so key = (p-1)/2 directly. No DLP algorithm needed.

### exploitation: ElGamal Trivial DLP When B = p-1 (Hack.lu 2017)

Apply the documented elgamal trivial dlp when b = p-1 (hack.lu 2017) technique with challenge-specific parameters and inspect the result.

```python
# Check for trivial case
if (B + 1) == p:
    key = (p - 1) // 2
    # Verify
    assert pow(g, key, p) == B
    # Decrypt ElGamal: shared_secret = pow(ephemeral, key, p)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#elgamal-trivial-dlp-when-b-p-1-hacklu-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
