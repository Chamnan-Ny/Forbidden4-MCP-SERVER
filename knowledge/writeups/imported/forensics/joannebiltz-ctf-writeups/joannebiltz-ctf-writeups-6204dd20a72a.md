# Wimble (forensics, 808 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AAE09452E455B99D`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/forensics_wimble/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_wimble/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Using file on the downloaded file gives us: fetch: Windows imaging (WIM) image v1.13, XPRESS compressed, reparse point fixup Windows Imaging Format (WIM) is used for the creation and distribution of disk image files. Tried a tool to read the .pf files WinPrefetchView. Windows Prefetch did not give me the ability to search within all of the files and directories. I installed PECmd.exe and .NET 6 to give that a try. Ran PECmd in the windows CLI and output the results to a txt file. Open the resulting text file and search for "<REDACTED_FLAG>" will give you the flag.

## Concept

Using file on the downloaded file gives us: fetch: Windows imaging (WIM) image v1.13, XPRESS compressed, reparse point fixup Windows Imaging Format (WIM) is used for the creation and distribution of disk image files. Tried a tool to read the .pf files WinPrefetchView. Windows Prefetch did not give me the ability to search within all of the files and directories. I installed PECmd.exe and .NET 6 to give that a try. Ran PECmd in the windows CLI and output the results to a txt file. Open the resulting text file and search for "<REDACTED_FLAG>" will give you the flag.

## Objective

Reproduce the documented solution for Wimble (forensics, 808 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Using file on the downloaded file gives us: fetch: Windows imaging (WIM) image v1.13, XPRESS compressed, reparse point fixup Windows Imaging Format (WIM) is used for the creation and distribution of disk image files. Tried a tool to read the .pf files WinPrefetchView. Windows Prefetch did not give me the ability to search within all of the files and directories. I installed PECmd.exe and .NET 6 to give that a try. Ran PECmd in the windows CLI and output the results to a txt file. Open the result

**Expected:** gives us: fetch: Windows imaging (WIM) image v1.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/forensics_wimble/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/forensics_wimble/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
