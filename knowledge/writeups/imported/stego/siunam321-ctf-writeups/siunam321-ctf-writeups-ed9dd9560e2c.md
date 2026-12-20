# Weird

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-240EC9DFC00D5182`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Steganography/Weird/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Steganography/Weird/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

This file was supposed to contain a secret message but it looks like just a blank page. Something weird is going on here.

## Concept

This file was supposed to contain a secret message but it looks like just a blank page. Something weird is going on here.

## Objective

Reproduce the documented solution for Weird and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file, exiftool

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a PNG image file. First, we can try to read it's metadata via exiftool: However, nothing interesting. Then, I decided to upload that image to aperisolve.fr, which is an online tool to solve steganography challenge: Boom! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/Weird)-[2023.04.02|19:23:17(HKT)]
└> file blank.png
blank.png: PNG image data, 600 x 600, 8-bit/color RGBA, non-interlaced
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/Weird)-[2023.04.02|19:23:23(HKT)]
└> exiftool blank.png  
ExifTool Version Number         : 12.57
File Name                       : blank.png
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Steganography/Weird/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Steganography/Weird/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
