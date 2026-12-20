# basic-mod2 picoCTF 2022 Solution - picoctf 2022 basic mod2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDBE04A1BAC8E670`
> Repository: url/picoctfsolutions-com-6bc2d63463
> Original path: https://picoctfsolutions.com/picoctf-2022-basic-mod2
> Source: https://picoctfsolutions.com/picoctf-2022-basic-mod2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The follow-up to basic-mod1 swaps the modulus to 41 and asks for the modular inverse of each value before mapping 1-26 to letters, 27-36 to digits, and 37 to underscore.

## Concept

The follow-up to basic-mod1 swaps the modulus to 41 and asks for the modular inverse of each value before mapping 1-26 to letters, 27-36 to digits, and 37 to underscore.

## Objective

Apply the documented picoctf 2022 basic mod2 technique when a challenge shows the same pattern.

## Prerequisites

- Cipher Identifier & Auto-DecoderPaste any ciphertext and the tool auto-runs every common decoder (base64, hex, Morse, ROT, Atbash, Bacon, binary, decimal, URL) and ranks the results by English-likeness.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The follow-up to basic-mod1 swaps the modulus to 41 and asks for the modular inverse of each value before mapping 1-26 to letters, 27-36 to digits, and 37 to underscore.
- picoctf 2022 basic mod2

## Tools

wget, python

## Phases

### analysis: Recognize picoctf 2022 basic mod2

The follow-up to basic-mod1 swaps the modulus to 41 and asks for the modular inverse of each value before mapping 1-26 to letters, 27-36 to digits, and 37 to underscore.

### exploitation: picoctf 2022 basic mod2

Apply the documented picoctf 2022 basic mod2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/180/message.txt
```

### analysis: picoctf 2022 basic mod2 (implementation 2)

Apply the documented picoctf 2022 basic mod2 technique with challenge-specific parameters and inspect the result.

```bash
cat
 message.txt
```

### analysis: picoctf 2022 basic mod2 (implementation 3)

Apply the documented picoctf 2022 basic mod2 technique with challenge-specific parameters and inspect the result.

**Expected:** sed
 -e
 "s/^/[/"
 -e
 's/ *$//'
 -e
 "s/$/]/"
 -e
 "s/ /, /g"
 message.txt

## Source

- Repository: `url/picoctfsolutions-com-6bc2d63463`
- Path: `https://picoctfsolutions.com/picoctf-2022-basic-mod2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-basic-mod2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
