# miniRSA picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9138818994DAB839`
> Repository: url/picoctfsolutions-com-e36afda578
> Original path: https://picoctfsolutions.com/picoctf-2019-minirsa
> Source: https://picoctfsolutions.com/picoctf-2019-minirsa
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

RSA with a very small public exponent (e=3) and an unpadded message is provided. Can you decrypt the ciphertext? Setup Download the file containing the RSA parameters (N, e, c) from the challenge page. Install gmpy2 for arbitrary-precision integer roots: pip3 install gmpy2

## Concept

RSA with a very small public exponent (e=3) and an unpadded message is provided. Can you decrypt the ciphertext? Setup Download the file containing the RSA parameters (N, e, c) from the challenge page. Install gmpy2 for arbitrary-precision integer roots: pip3 install gmpy2

## Objective

Reproduce the documented solution for miniRSA picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, pwntools, file, gmpy2, sage

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The RSA Attacks for CTF guide covers the small public exponent (e=3 cube root) attack used here, plus weak modulus, Wiener, and RSA oracle techniques. 1. Step 1Understand why e=3 is dangerous without paddingObservationThe public exponent is e=3 and nothing mentions padding. If the message is short enough, m^3 may be smaller than N, so the modular reduction never fires and a plain integer cube root recovers it

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e36afda578`
- Path: `https://picoctfsolutions.com/picoctf-2019-minirsa`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-minirsa

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
