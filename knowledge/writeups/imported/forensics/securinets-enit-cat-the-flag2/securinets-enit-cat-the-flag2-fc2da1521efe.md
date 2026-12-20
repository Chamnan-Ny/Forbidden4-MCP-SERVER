# Challenge 8: DAMAZE — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24A1B605FCDED404`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge8_damaze/WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge8_damaze/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You’re given damaze_start.zip, which actually opens as a 7z archive. Every layer contains multiple branches; only one continues. Periodically, archives are passworded. The continue folder is named k33p_g01ng_; that is the password to use for that layer’s archive. Start: damaze_start.zip Goal: Extract until you find READ_ME.txt with the flag: <REDACTED_FLAG>

## Concept

You’re given damaze_start.zip, which actually opens as a 7z archive. Every layer contains multiple branches; only one continues. Periodically, archives are passworded. The continue folder is named k33p_g01ng_; that is the password to use for that layer’s archive. Start: damaze_start.zip Goal: Extract until you find READ_ME.txt with the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Challenge 8: DAMAZE — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Final

## Tools

python

## Phases

### analysis: Final

When you reach the terminal layer, open READ_ME.txt:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge8_damaze/WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge8_damaze/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
