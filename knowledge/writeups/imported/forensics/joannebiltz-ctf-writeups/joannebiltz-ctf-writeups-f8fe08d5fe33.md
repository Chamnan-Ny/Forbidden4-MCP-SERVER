# Unsupported Format 1, (forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FE647B8BE114E4A`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_patriot_ctf/forensics_unsupported_format_1/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_unsupported_format_1/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2023 Patriot CTF
**Difficulty:** 

## Description

My friend sent me a picture of his brand new computer, but something strange happened to it and now it says "Unsupported Format" when I try to open it. Can you try to help me recover the image?

## Concept

My friend sent me a picture of his brand new computer, but something strange happened to it and now it says "Unsupported Format" when I try to open it. Can you try to help me recover the image?

## Objective

Reproduce the documented solution for Unsupported Format 1, (forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The jpeg file does not open. Use a hex editor (I use HxD to open the file. You can see an area that says CORRUPTED over and over. Remove everything with CORRUPTED and save the file. You are now able to open the image and get the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_patriot_ctf/forensics_unsupported_format_1/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_unsupported_format_1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
