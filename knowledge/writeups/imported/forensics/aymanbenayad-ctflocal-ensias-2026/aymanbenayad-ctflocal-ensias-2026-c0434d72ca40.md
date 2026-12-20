# corrupted

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D4AC5C2C15DE939F`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: dfir/corrupted/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/corrupted/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: "Help, a cosmic ray particule hit my file and it won't execute now!" The file corrupted was provided.

## Concept

Description: "Help, a cosmic ray particule hit my file and it won't execute now!" The file corrupted was provided.

## Objective

Reproduce the documented solution for corrupted and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

strings, file

## Phases

### analysis: Writeup

corrupted is a binary file. Using the file command does not detect any known format and only reports a data file, which suggests that the file either has no header or a corrupted header. Using strings, it becomes clear that this file is actually a compiled C (or closely related language) binary, but it cannot be executed in its current state. The file is expected to be an ELF binary, whose header should start with 0x7f454c46. However, this file starts with 0x7f455046. By modifying the header to

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `dfir/corrupted/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/corrupted/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
