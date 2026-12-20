# b00tl3gRSA2 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0BFD7C8AEF6D96E`
> Repository: url/picoctfsolutions-com-e17f8fb921
> Original path: https://picoctfsolutions.com/picoctf-2019-b00tl3grsa2
> Source: https://picoctfsolutions.com/picoctf-2019-b00tl3grsa2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

In this RSA challenge, d is much bigger than e. The server encrypted the message using d instead of e. Can you recover the flag? Connect to the server to get c, n, and e. Setup Remote Connect to the challenge server to receive c, n, and e.

## Concept

In this RSA challenge, d is much bigger than e. The server encrypted the message using d instead of e. Can you recover the flag? Connect to the server to get c, n, and e. Setup Remote Connect to the challenge server to receive c, n, and e.

## Objective

Reproduce the documented solution for b00tl3gRSA2 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The RSA Attacks for CTF guide covers the small exponent attack, weak modulus, and other RSA vulnerabilities. 1. Step 1Understand why encrypting with d is reversible using eObservationThe server encrypts with d instead of e, and d is far larger than e. RSA is symmetric that way: because e*d is congruent to 1 mod phi(n), applying e to the ciphertext undoes an encryption done with d.The challenge says 'd is a lo

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e17f8fb921`
- Path: `https://picoctfsolutions.com/picoctf-2019-b00tl3grsa2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-b00tl3grsa2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
