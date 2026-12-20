# Ayer Menged — EXIF Hidden Token

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83BEB1D276FBA68D`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/forensics/Ayer Menged — EXIF Hidden Token.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Ayer%20Menged%20—%20EXIF%20Hidden%20Token.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

An aviation enthusiast posted a photo of an Ethiopian Airlines aircraft on a forum. An insider threat group allegedly hid an asset tracking key in the image structure. Extract the hidden verification token.

## Concept

The challenge provides a ZIP archive containing a single JPEG (ayer_menged.jpg, ~1.2 MB). Check the file type and extract metadata: The image is a legitimate photograph (Fujifilm X-T5, 3264×2448, taken near Bole International Airport, Addis Ababa).

## Objective

Reproduce the documented solution for Ayer Menged — EXIF Hidden Token and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial Analysis
- Flag

## Tools

file, exiftool

## Phases

### analysis: 1. Initial Analysis

The challenge provides a ZIP archive containing a single JPEG (ayer_menged.jpg, ~1.2 MB). Check the file type and extract metadata: The image is a legitimate photograph (Fujifilm X-T5, 3264×2448, taken near Bole International Airport, Addis Ababa).

```bash
file ayer_menged.jpg
exiftool ayer_menged.jpg
```

### flag_recovery: Flag

Decoded: "ayer menged osint verified"

**Expected:** [REDACTED]

## Lessons Learned

- When a challenge says data is hidden "in the image structure, not the pixels," check EXIF metadata before attempting LSB steganography.
- Tools like exiftool can dump all embedded metadata fields — the signal is often in an overlooked comment or custom field.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/forensics/Ayer Menged — EXIF Hidden Token.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/Ayer%20Menged%20—%20EXIF%20Hidden%20Token.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
