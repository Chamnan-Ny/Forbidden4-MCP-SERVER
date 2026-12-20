# Between Secrets and Lies (stenography, 12 solves, 300p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA997BF4073FB955`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_Pointer_Overflow/stego_between_secrets_and_lies/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/stego_between_secrets_and_lies/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 2023 Pointer Overflow
**Difficulty:** 

## Description

There are obvious colored pixels in the bottom right corner.

## Concept

There are obvious colored pixels in the bottom right corner.

## Objective

Reproduce the documented solution for Between Secrets and Lies (stenography, 12 solves, 300p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task analysis
- Solution

## Tools

strings, binwalk, exiftool, zsteg, foremost

## Phases

### analysis: Task analysis

There are obvious colored pixels in the bottom right corner.

### exploitation: Solution

Used stegonline to extract the LSB. It took a lot of trial and error but finally got the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_Pointer_Overflow/stego_between_secrets_and_lies/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_Pointer_Overflow/stego_between_secrets_and_lies/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
