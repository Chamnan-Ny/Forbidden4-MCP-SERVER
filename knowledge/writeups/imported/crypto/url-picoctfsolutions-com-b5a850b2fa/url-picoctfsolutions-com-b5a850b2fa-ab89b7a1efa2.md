# Easy1 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA2DF4C3379A525B`
> Repository: url/picoctfsolutions-com-b5a850b2fa
> Original path: https://picoctfsolutions.com/picoctf-2019-easy1
> Source: https://picoctfsolutions.com/picoctf-2019-easy1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

The one-time pad can be unbreakable when used correctly - but can you break this one? A Vigenere-style lookup table, the key SOLVECRYPTO, and ciphertext UFJKXQZQUNB are provided. Setup Download the table image or text file from the challenge page.

## Concept

The one-time pad can be unbreakable when used correctly - but can you break this one? A Vigenere-style lookup table, the key SOLVECRYPTO, and ciphertext UFJKXQZQUNB are provided. Setup Download the table image or text file from the challenge page.

## Objective

Reproduce the documented solution for Easy1 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Use the OTP table to decrypt each characterObservationThe challenge hands you a Vigenere lookup table, a repeating keyword (SOLVECRYPTO), and the ciphertext UFJKXQZQUNB. That is everything needed to decrypt straight off the table, no code required.For each position, find the row indexed by the key letter (S, O, L, V, E, C, R, Y, P, T, O) and scan across that row to find the column that matches the ci

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-b5a850b2fa`
- Path: `https://picoctfsolutions.com/picoctf-2019-easy1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-easy1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
