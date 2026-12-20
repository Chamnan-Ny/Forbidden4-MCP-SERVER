# File types picoCTF 2022 Solution - picoctf 2022 file types

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B95CDB179405CD21`
> Repository: url/picoctfsolutions-com-6ecd6807ef
> Original path: https://picoctfsolutions.com/picoctf-2022-file-types
> Source: https://picoctfsolutions.com/picoctf-2022-file-types
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The provided PDF is actually a shell archive containing multiple nested formats (ar, cpio, bzip2, gzip, lzip, etc.). Extract them sequentially until you reach ASCII text, then hex-decode the contents.

## Concept

The provided PDF is actually a shell archive containing multiple nested formats (ar, cpio, bzip2, gzip, lzip, etc.). Extract them sequentially until you reach ASCII text, then hex-decode the contents.

## Objective

Apply the documented picoctf 2022 file types technique when a challenge shows the same pattern.

## Prerequisites

- File Magic IdentifierIdentify file types from magic numbers. Paste hex bytes or drop a file to detect PNG, JPEG, ZIP, PDF, ELF, PCAP, SQLite, and dozens of other formats.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The provided PDF is actually a shell archive containing multiple nested formats (ar, cpio, bzip2, gzip, lzip, etc.). Extract them sequentially until you reach ASCII text, then hex-
- picoctf 2022 file types

## Tools

file

## Phases

### analysis: Recognize picoctf 2022 file types

The provided PDF is actually a shell archive containing multiple nested formats (ar, cpio, bzip2, gzip, lzip, etc.). Extract them sequentially until you reach ASCII text, then hex-decode the contents.

### exploitation: picoctf 2022 file types

Apply the documented picoctf 2022 file types technique with challenge-specific parameters and inspect the result.

```bash
sh
 Flag.pdf
```

### analysis: picoctf 2022 file types (implementation 2)

Apply the documented picoctf 2022 file types technique with challenge-specific parameters and inspect the result.

**Expected:** ar
 x
 flag

### analysis: picoctf 2022 file types (implementation 3)

Apply the documented picoctf 2022 file types technique with challenge-specific parameters and inspect the result.

**Expected:** cpio
 --file
 flag.cpio
 -i

## Source

- Repository: `url/picoctfsolutions-com-6ecd6807ef`
- Path: `https://picoctfsolutions.com/picoctf-2022-file-types`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-file-types

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
