# Shiro Hero

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F75039482C0854A`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: crypto/shiro-hero/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/crypto/shiro-hero/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

shiro-hero.tar.xz contains the following files for the challenge: chal.py: Generates output.txt for the challenge. ecc.py: ECDSA Implementation with the vulnerable PRNG prng.py: Xorshiro256++ Python implementation output.txt: Contains a single signature + message pair, the public key, and the encrypted flag.

## Concept

shiro-hero.tar.xz contains the following files for the challenge: chal.py: Generates output.txt for the challenge. ecc.py: ECDSA Implementation with the vulnerable PRNG prng.py: Xorshiro256++ Python implementation output.txt: Contains a single signature + message pair, the public key, and the encrypted flag.

## Objective

Reproduce the documented solution for Shiro Hero and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `crypto/shiro-hero/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/crypto/shiro-hero/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
