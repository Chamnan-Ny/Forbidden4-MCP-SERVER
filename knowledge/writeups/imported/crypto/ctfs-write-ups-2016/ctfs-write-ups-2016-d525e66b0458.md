# Cyber Security Challenge 2016: BSOD Quote

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCD3138E8DC27D08`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Cryptography/BSOD-quote/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/BSOD-quote/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Cryptography Points: 15 Challenge designer: Nico Callens Description: Find the flag in this file. The solution is enclosed between quotes.

## Concept

Category: Cryptography Points: 15 Challenge designer: Nico Callens Description: Find the flag in this file. The solution is enclosed between quotes.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: BSOD Quote and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

A .src (screensaver) file can be unzipped which will return all of the images used in the screensaver. Open GIMP, File -> Open as Layers, select all the screensaver images Select Tools -> Paint Tools -> Bucket Fill and set the Mode to Color erase. Now for each of the layers click on the blue background. All of the letters will show and the solution will be visible.

```bash
unzip BSOD.src
```

**Expected:** return all of the images used in the screensaver.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Cryptography/BSOD-quote/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/BSOD-quote/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
