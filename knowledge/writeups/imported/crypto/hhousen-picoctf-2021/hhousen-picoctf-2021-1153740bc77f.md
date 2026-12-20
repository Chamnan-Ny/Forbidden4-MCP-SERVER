# Double DES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29C92CB16F323DA6`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/Double DES/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Double%20DES/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

I wanted an encryption service that's more secure than regular DES, but not as slow as 3DES... The flag is not in standard format. nc mercury.picoctf.net 1903 ddes.py ddes.py

## Concept

I wanted an encryption service that's more secure than regular DES, but not as slow as 3DES... The flag is not in standard format. nc mercury.picoctf.net 1903 ddes.py ddes.py

## Objective

Reproduce the documented solution for Double DES and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, strings

## Phases

### exploitation: Solution

1. Connect to get the encrypted flag: nc mercury.picoctf.net 1903 to get 6f745ccee635f76746be185541b9f9c046b8d707f93d0522e2325fb041c59ec7bbbaa818d7c51381. For this challenge we will need a set of plaintext and ciphertext strings so I encrypt 13371337 and get 8f45ca8a9264c2aa back as the encrypted data. 2. Regular DES is vulnerable to bruteforce since it only uses an 8 byte key. Triple DES is used to remedy this, but it too is now insecure. Since we are able to obtain a set of plaintext and ciphe

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/Double DES/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Double%20DES/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
