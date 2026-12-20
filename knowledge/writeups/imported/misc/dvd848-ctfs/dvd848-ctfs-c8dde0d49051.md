# Floppy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92A723986C616D5F`
> Repository: Dvd848/CTFs
> Original path: 2018_GoogleCTF_BQ/Floppy.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_GoogleCTF_BQ/Floppy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018 GoogleCTF BQ
**Difficulty:** 

## Description

Using the credentials from the letter, you logged in to the Foobanizer9000-PC. It has a floppy drive...why? There is an .ico file on the disk, but it doesn't smell right.. A binary file was attached.

## Concept

Using the credentials from the letter, you logged in to the Foobanizer9000-PC. It has a floppy drive...why? There is an .ico file on the disk, but it doesn't smell right.. A binary file was attached.

## Objective

Reproduce the documented solution for Floppy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)

## Tools

file, binwalk

## Phases

### exploitation: Solution:

Let's inspect the attached file: It looks like a harmless icon file... or does it? Extract with binwalk and inspect: The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/google/floppy# binwalk foo.ico

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
765           0x2FD           Zip archive data, at least v2.0 to extract, compressed size: 123, uncompressed size: 136, name: driver.txt
956           0x3BC           Zip archive data, at least v2.0 to extract, compressed size: 214, uncompressed size: 225, name: www.com
1392          0x570           End of Zip archive, footer length: 22
```

**Expected:** root@kali:/media/sf_CTFs/google/floppy# file foo.ico
foo.ico: MS Windows icon resource - 1 icon, 32x32, 16 colors

### exploitation: Solution: (command 2)

Let's inspect the attached file: It looks like a harmless icon file... or does it? Extract with binwalk and inspect: The flag: <REDACTED_FLAG>

```bash
root@kali:/media/sf_CTFs/google/floppy# binwalk foo.ico -e

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
765           0x2FD           Zip archive data, at least v2.0 to extract, compressed size: 123, uncompressed size: 136, name: driver.txt
956           0x3BC           Zip archive data, at least v2.0 to extract, compressed size: 214, uncompressed size: 225, name: www.com
1392          0x570           End of Zip archive, footer length: 22

root@kali:/media/sf_CTFs/google/floppy# cd _foo.ico.extracted/
root@kali:/media/sf_CTFs/google/floppy/_foo.ico.extracted# cat
2FD.zip     driver.txt  www.com
root@kali:/media/sf_CTFs/google/floppy/_foo.ico.extracted# cat driver.txt
This is the driver for the Aluminum-Key Hardware password storage device.
     <REDACTED_FLAG>

In case of emergency, run www.com
```

**Expected:** root@kali:/media/sf_CTFs/google/floppy# file foo.ico
foo.ico: MS Windows icon resource - 1 icon, 32x32, 16 colors

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_GoogleCTF_BQ/Floppy.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_GoogleCTF_BQ/Floppy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
