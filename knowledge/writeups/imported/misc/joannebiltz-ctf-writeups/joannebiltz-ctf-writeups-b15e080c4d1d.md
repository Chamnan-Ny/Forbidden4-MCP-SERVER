# With Desperation and Need (cracking, 16 solves, 300p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D17BB2CE2123009`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_Pointer_Overflow/crack_with_desperation_and_need/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crack_with_desperation_and_need/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Pointer Overflow
**Difficulty:** 

## Description

We need to figure out what the VeraCrypt file extension is and crack the password using the wordlist rockyou.txt.

## Concept

We need to figure out what the VeraCrypt file extension is and crack the password using the wordlist rockyou.txt.

## Objective

Reproduce the documented solution for With Desperation and Need (cracking, 16 solves, 300p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task analysis
- Solution

## Tools

file, hashcat

## Phases

### analysis: Task analysis

We need to figure out what the VeraCrypt file extension is and crack the password using the wordlist rockyou.txt.

### exploitation: Solution

The VeraCrypt file extension is .hs so we change the file to crack3.hs. "The hint in the description tells us: "The password is alphanumeric (A-Z, a-z, 0-9), contains no special characters, and the first three characters are gUn" Using the hint we grep the rockyou.txt file to crack.txt to use with hashcat. grep "^[A-Za-z0-9]" rockyou.txt > crack.txt We get lucky and only one password matches the hint given gUnGNmZg6E6x0k1RgrkS. No need to crack with hashcat. Download a Veracrypt Viewer to open t

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_Pointer_Overflow/crack_with_desperation_and_need/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/crack_with_desperation_and_need/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
