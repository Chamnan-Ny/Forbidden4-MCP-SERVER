# hideme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B0085C99F3C198A`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Forensics/hideme/hideme.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Forensics/hideme/hideme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: Forensics Tags : #steganography #image #binwalk

## Concept

100 points Category: Forensics Tags : #steganography #image #binwalk

## Objective

Reproduce the documented solution for hideme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, exiftool

## Phases

### exploitation: Solution

The binwalk utility identified a zip archive appended to the original flag image file : $ binwalk flag.png DECIMAL HEXADECIMAL DESCRIPTION 0 0x0 PNG image, 512 x 504, 8-bit/color RGBA, non-interlaced 41 0x29 Zlib compressed data, compressed 39739 0x9B3B Zip archive data, at least v1.0 to extract, name: secret/ 39804 0x9B7C Zip archive data, at least v2.0 to extract, compressed size: 2997, uncompressed size: 3152, name: secret/flag.png 43036 0xA81C End of Zip archive, footer length: 22 The zip ar

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Forensics/hideme/hideme.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Forensics/hideme/hideme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
