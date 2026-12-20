# Rivest-Shamir-Adleman, 410 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D06C4F3DE373127`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_buckeye_ctf/crypto_rivest_shamir_adleman/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/crypto_rivest_shamir_adleman/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2023 Buckeye CTF
**Difficulty:** 

## Description

Plug everything into the RSA calculator and get the flag.

## Concept

Plug everything into the RSA calculator and get the flag.

## Objective

Reproduce the documented solution for Rivest-Shamir-Adleman, 410 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction

## Tools

python

## Phases

### analysis: Introduction

We are given a Python program.

Documented artifact:
message = b"[REDACTED]"

m = int.from_bytes(message, "big")

p = 3782335750369249076873452958462875461053
q = 9038904185905897571450655864282572131579
e = 65537

n = p * q
et = (p - 1) * (q - 1)
d = pow(e, -1, et)

c = pow(m, e, n)

print(f"e = {e}")
print(f"n = {n}")
print(f"c = {c}")

# OUTPUT:
# e = 65537
# n = 34188170446514129546929337540073894418598952490293570690399076531159358605892687
# c = 414434392594516328988574008345806048885100152020577370739169085961419826266692

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_buckeye_ctf/crypto_rivest_shamir_adleman/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_buckeye_ctf/crypto_rivest_shamir_adleman/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
