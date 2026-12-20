# USN Journal Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F79194AD93D60F10`
> Repository: url/ctf-support-6776fc45df
> Original path: https://ctf.support/forensics/logs-and-system-artifacts/usn-journal/
> Source: https://ctf.support/forensics/logs-and-system-artifacts/usn-journal/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** CTF Support 6776 Fc 45 Df
**Difficulty:** 

## Description

The USN Journal ($Extend\$J) is part of the NTFS file system and records *every change* made to files and directories, creations, deletions, renames, and data writes. Examining $J can reconstruct activity timelines even after logs or prefetch files have been cleared. On NTFS volumes, the journal file resides at:

## Concept

The USN Journal ($Extend\$J) is part of the NTFS file system and records *every change* made to files and directories, creations, deletions, renames, and data writes. Examining $J can reconstruct activity timelines even after logs or prefetch files have been cleared. On NTFS volumes, the journal file resides at:

## Objective

Reproduce the documented solution for USN Journal Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction

## Tools

file

## Phases

### analysis: Introduction

The USN Journal ($Extend\$J) is part of the NTFS file system and records *every change* made to files and directories, creations, deletions, renames, and data writes. Examining $J can reconstruct activity timelines even after logs or prefetch files have been cleared. On NTFS volumes, the journal file resides at:

**Expected:** C:\$Extend\$J

## Source

- Repository: `url/ctf-support-6776fc45df`
- Path: `https://ctf.support/forensics/logs-and-system-artifacts/usn-journal/`
- Commit: ``
- URL: https://ctf.support/forensics/logs-and-system-artifacts/usn-journal/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
