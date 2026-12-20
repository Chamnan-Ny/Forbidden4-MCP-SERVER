# Mini RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80EA525BA3BF8A4E`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/Mini RSA/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Mini%20RSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

What happens if you have a small exponent? There is a twist though, we padded the plaintext so that (M e) is just barely larger than N. Let's decrypt this: ciphertext ciphertext

## Concept

What happens if you have a small exponent? There is a twist though, we padded the plaintext so that (M e) is just barely larger than N. Let's decrypt this: ciphertext ciphertext

## Objective

Reproduce the documented solution for Mini RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

1. I spent a while (2 hours) searching for resources to solve this. However, this Cryptography StackExchange comment is where I found the solution. Other helpful resources include: RSA Padding Schemes - Wikipedia#Padding_schemes), Cryptography StackExchange 1, Cryptography StackExchange 2, and Cryptography StackExchange 3 2. Without padding, encryption of m is m^e mod n: the message m is interpreted as an integer, then raised to exponent e, and the result is reduced modulo n. If e = 3 and m is s

**Expected:** the result is reduced modulo n.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/Mini RSA/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Mini%20RSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
