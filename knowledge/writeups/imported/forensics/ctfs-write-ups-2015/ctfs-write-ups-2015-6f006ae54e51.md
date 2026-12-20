# IBTeam Blackvalentine CTF 2015: Forensic6 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8E11CF946ED07C9`
> Repository: ctfs/write-ups-2015
> Original path: ibteam-blackvalentine-ctf-2015/forensic/forensic-6/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/forensic/forensic-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ibteam Blackvalentine CTF 2015
**Difficulty:** 

## Description

by polym We are given a pdf that contains nothing much: Applying exiftool on the PDF reveals that something is wrong with its xref table: We can open the pdf using any editor (such as vim) to find interesting hexadecimal characters that decoded yield a bit.ly link: This bit.ly link leads us to a QR code: We decode this QR code using an online QR decoder to get the flag, IrJendr4LSo3DirMan.

## Concept

by polym We are given a pdf that contains nothing much: Applying exiftool on the PDF reveals that something is wrong with its xref table: We can open the pdf using any editor (such as vim) to find interesting hexadecimal characters that decoded yield a bit.ly link: This bit.ly link leads us to a QR code: We decode this QR code using an online QR decoder to get the flag, IrJendr4LSo3DirMan.

## Objective

Reproduce the documented solution for IBTeam Blackvalentine CTF 2015: Forensic6 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, exiftool

## Phases

### analysis: Write-up

by polym We are given a pdf that contains nothing much: Applying exiftool on the PDF reveals that something is wrong with its xref table: We can open the pdf using any editor (such as vim) to find interesting hexadecimal characters that decoded yield a bit.ly link: This bit.ly link leads us to a QR code: We decode this QR code using an online QR decoder to get the flag, IrJendr4LSo3DirMan.

```bash
exiftool get.pdf
ExifTool Version Number         : 9.99
File Name                       : get.pdf
Directory                       : .
File Size                       : 1021 bytes
File Modification Date/Time     : 2015:12:26 01:58:57+01:00
File Access Date/Time           : 2015:12:26 02:48:37+01:00
File Inode Change Date/Time     : 2015:12:26 02:46:20+01:00
File Permissions                : rw-r--r--
File Type                       : PDF
File Type Extension             : pdf
MIME Type                       : application/pdf
PDF Version                     : 1.1
Linearized                      : No
Warning                         : Invalid xref table
```

**Expected:** [...]
 /JS (68 74 74 70 25 33 41 25 32 66 25 32 66 62 69 74 2e 6c 79 25 32 66 31 76 31 4e 6d 35 4d)
[...]
$ echo '68 74 74 70 25 33 41 25 32 66 25 32 66 62 69 74 2e 6c 79 25 32 66 31 76 31 4e 6d 35 4d' | xxd -r -p  && echo
http%3A%2f%2fbit.ly%2f1v1Nm5M

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ibteam-blackvalentine-ctf-2015/forensic/forensic-6/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ibteam-blackvalentine-ctf-2015/forensic/forensic-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
