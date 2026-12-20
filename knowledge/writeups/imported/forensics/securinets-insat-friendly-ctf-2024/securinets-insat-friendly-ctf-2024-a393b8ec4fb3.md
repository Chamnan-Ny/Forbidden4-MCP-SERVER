# Hidden Secret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-157A6C760AFA2772`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Forensics/Hidden Secret/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/Hidden%20Secret/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

There’s a hidden secret lurking in this image.

## Concept

There’s a hidden secret lurking in this image.

## Objective

Reproduce the documented solution for Hidden Secret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, exiftool, steghide

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
╰─➤  exiftool hidden.jpeg
ExifTool Version Number         : 12.96
File Name                       : hidden.jpeg
Directory                       : .
File Size                       : 57 kB
File Modification Date/Time     : 2024:09:09 22:43:01+01:00
File Access Date/Time           : 2024:09:22 11:56:35+01:00
File Inode Change Date/Time     : 2024:09:09 22:45:01+01:00
File Permissions                : -rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
Comment                         : I hid something with this password '5bdae6bb388d42ef73570336d8babd42'. Can you see it?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ╰─➤  steghide extract -sf hidden.jpeg -xf extracted_secret.txt

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Forensics/Hidden Secret/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/Hidden%20Secret/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
