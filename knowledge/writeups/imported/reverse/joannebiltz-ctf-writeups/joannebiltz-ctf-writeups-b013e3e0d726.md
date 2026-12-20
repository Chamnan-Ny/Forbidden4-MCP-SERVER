# Cereal Killer 05 (reverse engineering)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1C1BFEF7896E63C`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/re_cereal_killer_05/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/re_cereal_killer_05/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

We think Dr. Geschichter of Lytton Labs likes to use his favorite monster cereal as a password for ALL of his accounts! See if you can figure out what it is, and keep it handy! Choose one of the binaries to work with. Enter the answer as <REDACTED_FLAG>. You are given a binary file.

## Concept

We think Dr. Geschichter of Lytton Labs likes to use his favorite monster cereal as a password for ALL of his accounts! See if you can figure out what it is, and keep it handy! Choose one of the binaries to work with. Enter the answer as <REDACTED_FLAG>. You are given a binary file.

## Objective

Reproduce the documented solution for Cereal Killer 05 (reverse engineering) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file

## Phases

### exploitation: Solution

Run the binary to see what it does: Nothing in strings. Looking at the binary in dogbolt I found the password for the program. Xen0M0rphMell0wz Running the binary with the password gives us the flag.

**Expected:** gives us the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/re_cereal_killer_05/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/re_cereal_killer_05/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
