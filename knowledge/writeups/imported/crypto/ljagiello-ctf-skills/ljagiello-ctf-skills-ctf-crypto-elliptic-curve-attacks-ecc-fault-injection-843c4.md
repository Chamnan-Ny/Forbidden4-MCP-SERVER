# CTF Crypto - Elliptic Curve Attacks - ECC Fault Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CA186D706D57DE8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecc-fault-injection
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Faulty Curves): Bit flip during ECC computation reveals private key bits.

## Concept

Apply the documented ECC Fault Injection technique when a challenge shows the same pattern.

## Objective

Apply the documented ECC Fault Injection technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Faulty Curves): Bit flip during ECC computation reveals private key bits.
- ECC Fault Injection

## Tools

python, gmpy2

## Phases

### analysis: Recognize ECC Fault Injection

(Faulty Curves): Bit flip during ECC computation reveals private key bits.

### exploitation: ECC Fault Injection

Apply the documented ecc fault injection technique with challenge-specific parameters and inspect the result.

```python
# Bit flip simulation: gmpy2.bit_flip(scalar, bit_i) or scalar ^ (1  key bit i affects computation
# Binary distinguisher: faulty_output == correct_output -> bit is 0
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#ecc-fault-injection

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
