# Anonymous

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-227C982FF5D792B9`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Anonymous.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Anonymous.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Blast from the Past challenges series In 2017, Anonymous hacked lectures and tutorials to promote the 2nd faculty party, they even hid a message in one of the frames... A PNG file was attached.

## Concept

Blast from the Past challenges series In 2017, Anonymous hacked lectures and tutorials to promote the 2nd faculty party, they even hid a message in one of the frames... A PNG file was attached.

## Objective

Reproduce the documented solution for Anonymous and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, zsteg

## Phases

### exploitation: Solution

Running zsteg on the file reveals the flag: The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/technion/Anonymous# zsteg anon.png
b1,g,lsb,xy         .. file: dBase III DBT, version number 0, next free block index 3183084812
b1,g,msb,xy         .. file: dBase III DBT, version number 0, next free block index 3177029680
b1,b,msb,xy         .. file: dBase III DBT, version number 0, next free block index 4196096609
b1,rgb,lsb,xy       .. file: dBase III DBT, version number 0, next free block index 2532068640
b2,g,lsb,xy         .. file: dBase III DBT, version number 0, next free block index 3148544642
b2,g,msb,xy         .. file: dBase III DBT, version number 0, next free block index 3713359681
b2,b,lsb,xy         .. file: dBase III DBT, version number 0, next free block index 3837465664
b2,rgba,lsb,xy      .. text: "<REDACTED_FLAG>"
b3,r,lsb,xy         .. file: MacBinary, more flags 0x7, Mon Feb  6 08:28:16 2040 INVALID date, modified Mon Feb  6 08:28:16 2040, type '    ' "I$\222H$\022A\004\020H$\020I$"
b3,g,msb,xy         .. file: dBase III DBT, version number 0, next free block index 2454414338
b3,b,msb,xy         .. file: StarOffice Gallery theme l\0216h, 0 objects
b3,rgb,msb,xy       .. file: 0420 Alliant virtual executable not stripped
b4,r,lsb,xy         .. file: raw G3 (Group 3) FAX, byte-padded
b4,g,lsb,xy         .. text: "2211#\"21\""
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Anonymous.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Anonymous.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
