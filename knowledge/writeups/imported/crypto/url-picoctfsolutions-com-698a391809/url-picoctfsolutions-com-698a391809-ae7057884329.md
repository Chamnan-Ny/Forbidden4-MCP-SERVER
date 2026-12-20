# Mod 26 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3732B962A45C469`
> Repository: url/picoctfsolutions-com-698a391809
> Original path: https://picoctfsolutions.com/picoctf-2021-mod-26
> Source: https://picoctfsolutions.com/picoctf-2021-mod-26
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

Cryptography can be easy, do you know what ROT13 is? <REDACTED_FLAG>

## Concept

Cryptography can be easy, do you know what ROT13 is? <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Mod 26 picoCTF 2021 Solution and recover the flag.

## Prerequisites

- Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, wireshark

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Apply ROT13ObservationThe ciphertext opens 'cvpbPGS{', the same length and shape as '<REDACTED_FLAG>', so a fixed letter shift is at work. The distance from c to p is 13, and the title 'Mod 26' confirms ROT13.ROT13 rotates each letter by 13 positions in the alphabet. The tr command maps A-Z to N-ZA-M and a-z to n-za-m, effectively applying the cipher. Run the command with the ciphertext to recover the flag.

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-698a391809`
- Path: `https://picoctfsolutions.com/picoctf-2021-mod-26`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-mod-26

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
