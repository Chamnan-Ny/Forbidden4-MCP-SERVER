# Unpacking 1337 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0538539DCED0DF2`
> Repository: joezid/ASCWG-Quals-2022-Writeups
> Original path: Unpacking 1337-Hard/Unpacking 1337_Writeup.pdf
> Source: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/Unpacking%201337-Hard/Unpacking%201337_Writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Overview: The challenge goal is to find the correct password which is the flag the challenge consists of two stages the first one is a loader which is used to decrypt and load the other executable in memory which is a VM that does some checks against the flag.

## Concept

The loader calls the function sub_200130 which is used to decrypt the second stage executable and load it in memory and return the address of the OEP to execute the code of the second stage. First the rc4 key that will be used to decrypt the second stage will be decrypted. The key will be decrypted by xoring the 16 byte key with all the bytes of the loader. We can write a simple ida python script to decrypt the key then use it to decrypt the second stage executable. Now we have the second stage executable we can start analyzing it. The code contains alot of branches. The program starts by getting the user input and splits it into blocks of 4 bytes and finally checks the length of the input i

## Objective

Reproduce the documented solution for Unpacking 1337 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Binary Analysis

## Tools

python, file, z3

## Phases

### analysis: Step 2: Binary Analysis

The loader calls the function sub_200130 which is used to decrypt the second stage executable and load it in memory and return the address of the OEP to execute the code of the second stage. First the rc4 key that will be used to decrypt the second stage will be decrypted. The key will be decrypted by xoring the 16 byte key with all the bytes of the loader. We can write a simple ida python script to decrypt the key then use it to decrypt the second stage executable. Now we have the second stage

**Expected:** return the address of the OEP to execute the code of the second stage.

## Source

- Repository: `joezid/ASCWG-Quals-2022-Writeups`
- Path: `Unpacking 1337-Hard/Unpacking 1337_Writeup.pdf`
- Commit: `7474634cdfdb96e59597e633e15c1ba09f3be575`
- URL: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/Unpacking%201337-Hard/Unpacking%201337_Writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
