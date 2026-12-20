# 13 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6324A3196565683F`
> Repository: url/picoctfsolutions-com-a4bc70b4b8
> Original path: https://picoctfsolutions.com/picoctf-2019-13
> Source: https://picoctfsolutions.com/picoctf-2019-13
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

Cryptography can be easy, do you know what ROT13 is? Decrypt: <REDACTED_FLAG>

## Concept

Cryptography can be easy, do you know what ROT13 is? Decrypt: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 13 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Apply ROT13 using trObservationThe ciphertext starts 'cvpbPGS', which is 'picoCTF' shifted by 13 positions. That identifies the cipher as ROT13, and the rest of the string decodes the same way.ROT13 rotates each letter 13 positions in the alphabet. The tr command maps A-Z to N-ZA-M and a-z to n-za-m, effectively applying ROT13. Note that 'cvpbPGS' ROT13-decodes to 'picoCTF', confirming the cipher.bas

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-a4bc70b4b8`
- Path: `https://picoctfsolutions.com/picoctf-2019-13`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-13

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
