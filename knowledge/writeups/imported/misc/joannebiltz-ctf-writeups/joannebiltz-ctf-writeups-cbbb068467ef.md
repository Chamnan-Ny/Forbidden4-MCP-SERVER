# Aurora Compromise (SQL)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4786DB16882C0EB3`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/sql_aurora_compromise/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/sql_aurora_compromise/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

DEADFACE has taken responsibility for a partial database hack on a pharmacy tied to Aurora Pharmaceuticals. The hacked data consists of patient data, staff data, and information on drugs and prescriptions. We’ve managed to get a hold of the hacked data. Provide the first and last name of the patient that lives on a street called Hansons Terrace. Submit the flag as: <REDACTED_FLAG>. You are given a PDF file.

## Concept

DEADFACE has taken responsibility for a partial database hack on a pharmacy tied to Aurora Pharmaceuticals. The hacked data consists of patient data, staff data, and information on drugs and prescriptions. We’ve managed to get a hold of the hacked data. Provide the first and last name of the patient that lives on a street called Hansons Terrace. Submit the flag as: <REDACTED_FLAG>. You are given a PDF file.

## Objective

Reproduce the documented solution for Aurora Compromise (SQL) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

In the PDF I found the patient database that holds the addresses. Search for Hansons Terrace in the SQL file to get the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/sql_aurora_compromise/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/sql_aurora_compromise/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
