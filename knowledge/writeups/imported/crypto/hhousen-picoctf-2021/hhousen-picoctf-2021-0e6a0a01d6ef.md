# Easy Peasy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E397444D54F8D52B`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/Easy Peasy/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Easy%20Peasy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

A one-time pad is unbreakable, but can you manage to recover the flag? (Wrap with <REDACTED_FLAG>

## Concept

A one-time pad is unbreakable, but can you manage to recover the flag? (Wrap with <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Easy Peasy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, pwntools

## Phases

### exploitation: Solution

1. As stated in the description, this is a one-time pad challenge. One of the criteria of a one-time pad is that the key is never reused in part or in whole. We can modify the program so that it does not meet this requirement. 2. The significant bug in the otp.py script appears on lines 34-36: if stop >= KEY_LEN: stop = stop % KEY_LEN key = kf[start:] + kf[:stop] stop equals the previous ending point of the key plus the length of the new user input. However, if stop is greater than the key lengt

**Expected:** returned.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/Easy Peasy/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Easy%20Peasy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
