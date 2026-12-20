# Cyber Security Challenge 2016: In a jiffy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10CE49F6BADA1142`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Cryptography/In-a-jiffy/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/In-a-jiffy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Cryptography Points: 25 Challenge designer: Michiel Meersmans Description: Someone used this NSA-approved-backdoor-free encryption program to encrypt the following file. Can you decrypt the file and prove it’s not so secure after all? Hints: \#1: \#2: What's in a name?

## Concept

Category: Cryptography Points: 25 Challenge designer: Michiel Meersmans Description: Someone used this NSA-approved-backdoor-free encryption program to encrypt the following file. Can you decrypt the file and prove it’s not so secure after all? Hints: \#1: \#2: What's in a name?

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: In a jiffy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

We start off by taking a look at the script used for encrypting the file. The script starts off by generating a random 10 byte key and expands the key to the size of the file that needs to be encrypted by repeating it multiple times. This expanded key is than used in a simple XOR encryption. XOR encryptions have the property that if we XOR the ciphertext with the plaintext we’ll get the key. Looking at the file name of the encrypted file it contains “.gif” so it’s pretty safe to assume it’s a GI

```bash
python solve.py
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Cryptography/In-a-jiffy/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/In-a-jiffy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
