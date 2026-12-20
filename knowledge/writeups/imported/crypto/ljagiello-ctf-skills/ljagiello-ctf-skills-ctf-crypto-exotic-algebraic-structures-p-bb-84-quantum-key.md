# CTF Crypto - Exotic Algebraic Structures (Part 2) - BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-011FC5231D5E2447`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#bb-84-quantum-key-distribution-mitm-attack-plaidctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In simulated BB-84 QKD without authentication, perform a full man-in-the-middle by independently negotiating with both Alice and Bob.

## Concept

Apply the documented BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- In simulated BB-84 QKD without authentication, perform a full man-in-the-middle by independently negotiating with both Alice and Bob.
- BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017)

## Tools

python

## Phases

### analysis: Recognize BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017)

In simulated BB-84 QKD without authentication, perform a full man-in-the-middle by independently negotiating with both Alice and Bob.

### exploitation: BB-84 Quantum Key Distribution MITM Attack (PlaidCTF 2017)

Apply the documented bb-84 quantum key distribution mitm attack (plaidctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Strategy: Always use basis Z, always send value 1 to Bob
# Alice side: measure in random bases, record results
# Bob side: always receives 1 in basis Z
# Bob's key = all 1s (known to attacker)
# Alice's key = attacker's measured qbit values

# Heuristic: throttle Bob's correct-guess count to match Alice's
# Both parties verify by comparing subset of bits — attacker controls both sides
for qbit in alice_qbits:
    my_basis = 'Z'  # always measure in Z basis
    my_value = measure(qbit, my_basis)
    send_to_bob(basis='Z', value=1)  # always send 1

# After basis reconciliation:
# key_with_alice = [measured values where bases matched]
# key_with_bob = [all 1s]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#bb-84-quantum-key-distribution-mitm-attack-plaidctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
