# Big E

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E901EAB992837794`
> Repository: patorsiang/ctf-writeups
> Original path: events/2025/la-ctf/crypto/big-e/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/big-e/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** LA CTF 2025
**Difficulty:** 

## Description

The challenge gives two RSA ciphertexts encrypted under the same modulus with different public exponents.

## Concept

The challenge gives two RSA ciphertexts encrypted under the same modulus with different public exponents.

## Objective

Reproduce the documented solution for Big E and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Walkthrough

## Tools

python

## Phases

### exploitation: Solution Walkthrough

Use the extended Euclidean algorithm to find a and b such that a * e1 + b * e2 = 1. If either coefficient is negative, invert that ciphertext modulo n. Then compute: Convert the resulting integer back to bytes.

```python
pt = pow(ct_1, a, n) * pow(ct_2, b, n) % n
```

## Lessons Learned

- Reusing an RSA modulus across related messages is dangerous.
- The extended Euclidean algorithm is a practical crypto tool, not just theory.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2025/la-ctf/crypto/big-e/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/big-e/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
