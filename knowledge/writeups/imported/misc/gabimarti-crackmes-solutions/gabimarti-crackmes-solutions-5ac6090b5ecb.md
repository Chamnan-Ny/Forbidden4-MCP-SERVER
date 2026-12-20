# Shad3-Keyg3n M1#1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E13DFC8B39629A1F`
> Repository: gabimarti/crackmes-solutions
> Original path: crackmes.one/Shad3-Keyg3n_M1/b1h0-Shad3-Keyg3n_M1.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/Shad3-Keyg3n_M1/b1h0-Shad3-Keyg3n_M1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We have here a crackme that asks it to break and generate a keygen. It claims to be cross-platform, but the binary is only in ELF format for Linux. Let's start with the static analysis with Ghidra ...

## Concept

After carrying out the initial analysis, looking for the main() function and substituting some variable names to make the code clearer and easier to understand, we have the following function. We are asked to enter a password that will be stored in a variable that we will call "user_input_pass", and then the check_key() function is called to check if the password is correct. The function returns a value other than 0 if we have found the correct password. Here we can observe 3 conditions (or 2 if we reduce the first two if in one with and condition): 1) The password length must be greater than 7 and less than 11. That is, it can be 8, 9 or 10 characters. 2) The sum of the ASCII values of all

## Objective

Reproduce the documented solution for Shad3-Keyg3n M1#1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra's static analysis

## Tools

strings, ghidra

## Phases

### analysis: Ghidra's static analysis

After carrying out the initial analysis, looking for the main() function and substituting some variable names to make the code clearer and easier to understand, we have the following function. We are asked to enter a password that will be stored in a variable that we will call "user_input_pass", and then the check_key() function is called to check if the password is correct. The function returns a value other than 0 if we have found the correct password. Here we can observe 3 conditions (or 2 if

**Expected:** returns a value other than 0 if we have found the correct password.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `crackmes.one/Shad3-Keyg3n_M1/b1h0-Shad3-Keyg3n_M1.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/Shad3-Keyg3n_M1/b1h0-Shad3-Keyg3n_M1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
