# Congratulations, (forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FA09034C658501E`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_patriot_ctf/forensics_congratulations/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_congratulations/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2023 Patriot CTF
**Difficulty:** 

## Description

Congratulations on making it this far, here's an email attachment.

## Concept

Congratulations on making it this far, here's an email attachment.

## Objective

Reproduce the documented solution for Congratulations, (forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The downloaded file is a Word document. Use olevba --reveal Congratulations.docm which helps extract any macros in the Word document. This section looked promising: [char]0x50 + [char]0x43 + [char]0x54 + [char]0x46 + [char]0x7B + [char]0x33 + [char]0x6E + [char]0x34 + [char]0x62 + [char]0x6C + [char]0x33 + [char]0x5F + [char]0x6D + [char]0x34 + [char]0x63 + [char]0x72 + [char]0x30 + [char]0x35 + [char]0x5F + [char]0x70 + [char]0x6C + [char]0x7A + [char]0x5F + [char]0x32 + [char]0x37 + [char]0x33

**Expected:** reveal Congratulations.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_patriot_ctf/forensics_congratulations/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_congratulations/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
