# It's Not My Fault 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91C529D177B71DCE`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/It's Not My Fault 1/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/It's%20Not%20My%20Fault%201/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

What do you mean RSA with CRT has an attack that's not a fault attack? Connect with nc mercury.picoctf.net 26695. not_my_fault.py not_my_fault.py

## Concept

What do you mean RSA with CRT has an attack that's not a fault attack? Connect with nc mercury.picoctf.net 26695. not_my_fault.py not_my_fault.py

## Objective

Reproduce the documented solution for It's Not My Fault 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, gmpy2

## Phases

### exploitation: Solution

1. The first step of this problem is to get past the MD5 proof-of-work. We need to find a string that starts with a random 5 character long string and creates an MD5 hash that ends with a string of 6 random hex characters. This can be bruteforced with a simple script. 2. After we complete the md5 proof-of-work section, we are shown the public modulus and a clue, which is the public exponent. There is a function called get_flag that is called and will print the flag if we pass in p+q in less than

**Expected:** shown the public modulus and a clue, which is the public exponent.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/It's Not My Fault 1/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/It's%20Not%20My%20Fault%201/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
