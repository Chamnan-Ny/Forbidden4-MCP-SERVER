# Disk, disk, sleuth! II

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B626A1AE5E5E132C`
> Repository: HHousen/PicoCTF-2021
> Original path: Forensics/Disk, disk, sleuth! II/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Forensics/Disk,%20disk,%20sleuth!%20II/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

All we know is the file with the flag is named down-at-the-bottom.txt... Disk image: dds2-alpine.flag.img.gz dds2-alpine.flag.img.gz

## Concept

All we know is the file with the flag is named down-at-the-bottom.txt... Disk image: dds2-alpine.flag.img.gz dds2-alpine.flag.img.gz

## Objective

Reproduce the documented solution for Disk, disk, sleuth! II and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, autopsy, sleuthkit

## Phases

### exploitation: Solution

1. Using the TSK Tool Overview website we can find that the fls command can list all files in a directory. We specify the -r, which means recursive so it will scan the entire disk image, and -p, so it prints the full path, flags. The -o flag is the offset of the partition we want to use, which can be dounf by running mmls dds2-alpine.flag.img. Finally, we search the output using grep for the name of the file given in the challenge description. So, the resulting command looks as follows: fls -r -

**Expected:** output using grep for the name of the file given in the challenge description.

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Forensics/Disk, disk, sleuth! II/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Forensics/Disk,%20disk,%20sleuth!%20II/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
