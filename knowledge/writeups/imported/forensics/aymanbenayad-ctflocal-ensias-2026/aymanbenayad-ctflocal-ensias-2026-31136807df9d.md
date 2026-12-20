# secure folder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-331BC9C91EEF20E2`
> Repository: aymanbenayad/CTFLocal-ENSIAS-2026
> Original path: dfir/secure_folder/solve/README.md
> Source: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/secure_folder/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTFLocal ENSIAS 2026
**Difficulty:** 

## Description

Description: “Strengthening your password by adding numbers is necessary. For example, my standard password ends with the year my team won the Nations League.” The file secret.zip is provided.

## Concept

Description: “Strengthening your password by adding numbers is necessary. For example, my standard password ends with the year my team won the Nations League.” The file secret.zip is provided.

## Objective

Reproduce the documented solution for secure folder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file, hashcat

## Phases

### analysis: Writeup

The objective is to recover the password used to protect secret.zip. The hint indicates that the password ends with the year in which the user’s team won the Nations League. The possible years are 2019, 2021, 2023, and 2025. First, a list of candidate years is created: echo '2019\n2021\n2023\n2025\n' > years.lst The ZIP hash is then extracted using: zip2john secret.zip > hash.txt The output is cleaned to keep only the PKZIP hash format compatible with Hashcat: grep -o '\$pkzip\$.*\$/pkzip\$' has

**Expected:** output is cleaned to keep only the PKZIP hash format compatible with Hashcat: grep -o '\$pkzip\$.

## Source

- Repository: `aymanbenayad/CTFLocal-ENSIAS-2026`
- Path: `dfir/secure_folder/solve/README.md`
- Commit: `6ae0d27a4648397d2b4784a3ac4eb8da999f9e35`
- URL: https://github.com/aymanbenayad/CTFLocal-ENSIAS-2026/blob/6ae0d27a4648397d2b4784a3ac4eb8da999f9e35/dfir/secure_folder/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
