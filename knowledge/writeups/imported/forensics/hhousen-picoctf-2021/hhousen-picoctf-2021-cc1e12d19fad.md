# Disk, disk, sleuth!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-829BD3C223B78354`
> Repository: HHousen/PicoCTF-2021
> Original path: Forensics/Disk, disk, sleuth!/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Forensics/Disk,%20disk,%20sleuth!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Use srch_strings from the sleuthkit and some terminal-fu to find a flag in this disk image: dds1-alpine.flag.img.gz dds1-alpine.flag.img.gz

## Concept

Use srch_strings from the sleuthkit and some terminal-fu to find a flag in this disk image: dds1-alpine.flag.img.gz dds1-alpine.flag.img.gz

## Objective

Reproduce the documented solution for Disk, disk, sleuth! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

autopsy, sleuthkit

## Phases

### exploitation: Solution

1. Extract the disk by running gunzip dds1-alpine.flag.img.gz. 2. Make sure autopsy is installed (sudo apt install autopsy). 3. Use the srch_strings command as suggested by the challenge and then search for picoCTF: srch_strings dds1-alpine.flag.img | grep picoCTF

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Forensics/Disk, disk, sleuth!/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Forensics/Disk,%20disk,%20sleuth!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
