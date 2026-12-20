# An Innocent Employee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFA9A95EEDBB8724`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: forensics/an-innocent-employee/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/forensics/an-innocent-employee/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Our employee got hacked and claims he didn't do anything wrong! Can you find out how he was hacked? This is a quiz-style challenge with 7 questions answered via an interactive server.

## Concept

Our employee got hacked and claims he didn't do anything wrong! Can you find out how he was hacked? This is a quiz-style challenge with 7 questions answered via an interactive server.

## Objective

Reproduce the documented solution for An Innocent Employee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, autopsy

## Phases

### exploitation: Solution

1. Open the disk image in FTK Imager or Autopsy 2. Q1 — Check installed/recent apps → find Discord 3. Q2 — Navigate to Discord cache: C:\Users\bob\AppData\Roaming\discord\Cache\Cache_Data Use ChromeCacheViewer (same format as Chrome cache) Find 50.json → dialog between johnysainz_94219 and bob_12331 4. Q3 — Timestamp of the malicious link message: 2025-12-18 16:00:45 UTC 5. Q4 — Bob said he "noted" the password → check Microsoft Sticky Notes File: %AppData%\Microsoft\Sticky Notes\plum.sqlite + p

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `forensics/an-innocent-employee/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/forensics/an-innocent-employee/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
