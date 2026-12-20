# caesar picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF0CC04F55A82D45`
> Repository: url/picoctfsolutions-com-ba7b15645c
> Original path: https://picoctfsolutions.com/picoctf-2019-caesar
> Source: https://picoctfsolutions.com/picoctf-2019-caesar
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

Decrypt the message encrypted with a Caesar cipher. Hint: salting it won't help. The ciphertext appears inside the picoCTF{...} braces. Setup Download the file containing the ciphertext from the challenge page.

## Concept

Decrypt the message encrypted with a Caesar cipher. Hint: salting it won't help. The ciphertext appears inside the picoCTF{...} braces. Setup Download the file containing the ciphertext from the challenge page.

## Objective

Reproduce the documented solution for caesar picoCTF 2019 Solution and recover the flag.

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

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Brute-force all 26 Caesar shiftsObservationThe title names the Caesar cipher, and the ciphertext is a short lowercase string inside the braces. There are only 26 possible shifts, so trying all of them is faster and more reliable than reasoning out the right one.A Caesar cipher shifts each letter by a fixed amount. With only 26 possible keys, brute-force is trivial. Run the Python snippet below to pri

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-ba7b15645c`
- Path: `https://picoctfsolutions.com/picoctf-2019-caesar`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-caesar

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
