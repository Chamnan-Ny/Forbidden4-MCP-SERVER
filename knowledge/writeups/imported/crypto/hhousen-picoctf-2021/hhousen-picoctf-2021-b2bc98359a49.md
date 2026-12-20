# New Vignere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B915303E5D85A67`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/New Vignere/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/New%20Vignere/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Another slight twist on a classic, see if you can recover the flag. (Wrap with <REDACTED_FLAG>

## Concept

Another slight twist on a classic, see if you can recover the flag. (Wrap with <REDACTED_FLAG>

## Objective

Reproduce the documented solution for New Vignere and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

dcode

## Phases

### exploitation: Solution

1. This challenge is similar to New Caesar (the code is nearly identical) except its a Vignere cipher. 2. The hint for this challenge points to The Cryptanalysis section of Vigenère Cipher Wikipedia Page, which explains the "Kasiski examination". We can use an online Kasiski test tool to automatically find the key length to be 9. DCode shows that the key length could be 3, 9, or 6. 3. The Wikipedia page recommends using Kerckhoffs' method to discover the key letter (Caesar shift) for each column

**Expected:** shows that the key length could be 3, 9, or 6.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/New Vignere/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/New%20Vignere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
