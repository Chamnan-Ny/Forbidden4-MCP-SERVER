# Lookey here

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF33B4B650AD5FA6`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/Lookey_here.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Lookey_here.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/279

## Concept

Challenge link: https://learn.cylabacademy.org/library/279

## Objective

Reproduce the documented solution for Lookey here and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/279

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Forensics, grep
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES / MUBARAK MIKAIL

Description:
Attackers have hidden information in a very large mass of data in the past, maybe they are still doing it.

Download the data here.

Hints:
1. Download the file and search for the flag based on the known prefix.

### exploitation: Solution

The most efficient way to get the flag is to use grep with -o to only output the matched text and -E to say that your pattern is an extended regular expression For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/Lookey_here]
└─$ grep -oE '<REDACTED_FLAG>' anthem.flag.txt
<REDACTED_FLAG>
```

**Expected:** output the matched text and -E to say that your pattern is an extended regular expression For additional information, please see the references below.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/Lookey_here.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/Lookey_here.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
