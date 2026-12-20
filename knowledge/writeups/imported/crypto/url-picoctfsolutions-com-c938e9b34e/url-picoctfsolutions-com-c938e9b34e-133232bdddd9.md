# la cifra de picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D9E71BEF24ACF79`
> Repository: url/picoctfsolutions-com-c938e9b34e
> Original path: https://picoctfsolutions.com/picoctf-2019-la-cifra-de
> Source: https://picoctfsolutions.com/picoctf-2019-la-cifra-de
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

I found this cipher in an old book. Can you figure out what it says? Connect to the server to receive the ciphertext. Setup Remote Connect to the server to receive the Vigenere-encrypted ciphertext.

## Concept

I found this cipher in an old book. Can you figure out what it says? Connect to the server to receive the ciphertext. Setup Remote Connect to the server to receive the Vigenere-encrypted ciphertext.

## Objective

Reproduce the documented solution for la cifra de picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, cyberchef, dcode

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Identify the cipherObservationThe ciphertext keeps its word spacing and contains only letters, and the title 'la cifra de' is a clipped reference to Blaise de Vigenere. That points squarely at a Vigenere polyalphabetic substitution.The ciphertext uses only letters and preserves word spacing, which is characteristic of a Vigenere cipher. The challenge title 'la cifra de' refers to Blaise de Vigenere,

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-c938e9b34e`
- Path: `https://picoctfsolutions.com/picoctf-2019-la-cifra-de`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-la-cifra-de

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
