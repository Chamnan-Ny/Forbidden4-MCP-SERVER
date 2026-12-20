# Find Me? — Maria Telal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF10378C19E8BC60`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/forensics/Find Me — Maria Telal.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Find%20Me%20—%20Maria%20Telal.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

An APT hacker, Maria Telal, announced her big malware development phase. She said she is going to make undetectable malware, which is already on stage 2 of her dev plan. Can you spot her plan and know what she is up to?

## Concept

An APT hacker, Maria Telal, announced her big malware development phase. She said she is going to make undetectable malware, which is already on stage 2 of her dev plan. Can you spot her plan and know what she is up to?

## Objective

Reproduce the documented solution for Find Me? — Maria Telal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. GitHub Search
- 3. Repository Contents
- Flag

## Tools

file

## Phases

### analysis: 2. GitHub Search

Searching GitHub for "Maria Telal" reveals a repository:

**Expected:** Owner:  ruspaaa
Repo:   maria-telal
URL:    https://github.com/ruspaaa/maria-telal

### analysis: 3. Repository Contents

The repo contains a single file: top-secret-project.txt The to-do list directly references the challenge description ("Make undetectable malware", "get ready for stage 2") and contains the flag in the last item.

Documented artifact:
To do list:
- Make undetectable malware
- get ready for stage 2
- step ahead...
- [REDACTED]

### flag_recovery: Flag

Decoded: "was making malware for real"

**Expected:** [REDACTED]

## Lessons Learned

- Challenge titles and descriptions double as OSINT breadcrumbs — "Find Me?", "APT", "stage 2" all point to a public persona.
- Searching GitHub for a persona name can surface repositories that leak plans or flags.
- Read every file in a found repo, including "to-do lists" — flags are often hiding in plain sight.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/forensics/Find Me — Maria Telal.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Find%20Me%20—%20Maria%20Telal.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
