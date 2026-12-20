# Crack the Power picoMini by CMU-Africa Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BFADC51BC3913EE`
> Repository: url/picoctfsolutions-com-f43641381b
> Original path: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-power
> Source: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-power
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Picoctfsolutions Com F 43641381 B
**Difficulty:** 

## Description

RSA with a suspiciously small public exponent. When e is tiny and the message is short enough, the ciphertext is just m^e - no modular reduction occurs. Take the root directly. Setup Download or receive the RSA public key and ciphertext.

## Concept

RSA with a suspiciously small public exponent. When e is tiny and the message is short enough, the ciphertext is just m^e - no modular reduction occurs. Take the root directly. Setup Download or receive the RSA public key and ciphertext.

## Objective

Reproduce the documented solution for Crack the Power picoMini by CMU-Africa Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, gmpy2, pycryptodome

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check if modular reduction occurredObservationThe public exponent e is suspiciously small, and the challenge is called 'crack the power'. So the ciphertext may equal m^e as a plain integer, with no modular reduction, which opens the door to a direct integer root.If the exponent e is small (e.g., 3) and the message m is short, then m^e may be less than n, meaning c = m^e exactly - no reduction mod n t

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-f43641381b`
- Path: `https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-power`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-power

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
