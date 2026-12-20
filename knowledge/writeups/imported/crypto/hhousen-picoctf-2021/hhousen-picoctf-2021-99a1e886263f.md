# No Padding, No Problem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-099E84C34C3E124E`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/No Padding, No Problem/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/No%20Padding,%20No%20Problem/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Oracles can be your best friend, they will decrypt anything, except the flag's ciphertext. How will you break it? Connect with nc mercury.picoctf.net 30048.

## Concept

Oracles can be your best friend, they will decrypt anything, except the flag's ciphertext. How will you break it? Connect with nc mercury.picoctf.net 30048.

## Objective

Reproduce the documented solution for No Padding, No Problem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

1. We can use a Chosen Plaintext Attack because there is no padding (indicated by the challenge name) and because we can obtain a pair of ciphertext and plain text. 2. This Cryptography StackExchange answer explains the math behind this attack and this other answer gives a general overview. zweisamkeit/RSHack will automatically perform the attack. 3. Launch RSHack with python3 ./rshack.py and choose 6. Chosen Plaintext Attack. Enter the requested information that is given by the challenge: -n 15

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/No Padding, No Problem/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/No%20Padding,%20No%20Problem/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
