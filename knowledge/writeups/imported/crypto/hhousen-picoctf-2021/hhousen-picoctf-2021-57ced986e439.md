# Compress and Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FC29E85E0734955`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/Compress and Attack/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Compress%20and%20Attack/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Your goal is to find the flag. compress_and_attack.py nc mercury.picoctf.net 50899 compress_and_attack.py Source

## Concept

Your goal is to find the flag. compress_and_attack.py nc mercury.picoctf.net 50899 compress_and_attack.py Source

## Objective

Reproduce the documented solution for Compress and Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

1. Searching for the encryption used (Salsa20) suggests that there are no published attacks, so we'll need to look for a different attack vector. 2. Searching online for "compression and encryption" finds this StackOverflow question. Basically, since compression is applied before encryption and we control part of the text that is encrypted, we can strategically send payloads until the resulting cipher text length decreases. This idea is the basis for the CRIME exploit, which the StackOverflow qu

**Expected:** reveals this amazing GitHub repository: EiNSTeiN-/compression-oracle.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/Compress and Attack/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Compress%20and%20Attack/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
