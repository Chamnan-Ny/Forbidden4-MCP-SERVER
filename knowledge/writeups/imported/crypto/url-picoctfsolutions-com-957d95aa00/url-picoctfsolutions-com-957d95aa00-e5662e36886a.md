# New Vignere picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C8EA517386BAE95`
> Repository: url/picoctfsolutions-com-957d95aa00
> Original path: https://picoctfsolutions.com/picoctf-2021-new-vignere
> Source: https://picoctfsolutions.com/picoctf-2021-new-vignere
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** picoCTF
**Difficulty:** 

## Description

Another Vigenere cipher? This version uses a modified encoding. Decrypt the ciphertext to find the flag. Setup The ciphertext is provided with the challenge - no file to download.

## Concept

Another Vigenere cipher? This version uses a modified encoding. Decrypt the ciphertext to find the flag. Setup The ciphertext is provided with the challenge - no file to download.

## Objective

Reproduce the documented solution for New Vignere picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the New Vigenere encodingObservationThe name says 'New' and the ciphertext alphabet is only 16 letters, a through p. So this is not a standard Vigenere, and the extra base-16 nibble-encoding layer has to be understood before any cryptanalysis.The 'New' Vigenere differs from classical Vigenere by first encoding the plaintext into a restricted alphabet using a custom base16-like scheme befor

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-957d95aa00`
- Path: `https://picoctfsolutions.com/picoctf-2021-new-vignere`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-new-vignere

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
