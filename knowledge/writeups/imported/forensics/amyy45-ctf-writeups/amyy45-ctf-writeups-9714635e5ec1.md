# information

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEB0BB3DA9C5762B`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/information.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/information.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Challenge Name: information Category: Forensics Difficulty: Easy Platform: picoCTF 2021 Author: SUSIE Date: 26-02-26

## Concept

Reproduce the documented solution for information and recover the flag.

## Objective

Reproduce the documented solution for information and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download the File
- 3.2 Inspect Metadata with exiftool
- 3.2 Inspect Metadata with exiftool (command 2)
- 3.3 Decode the Base64 String

## Tools

wget, strings, file, binwalk, exiftool, steghide, zsteg

## Phases

### analysis: 3.1 Download the File

Perform the documented 3.1 Download the File step.

```bash
wget https://challenge-files.picoctf.net/c_wily_courier//cat.jpg
```

### analysis: 3.2 Inspect Metadata with exiftool

Output (relevant portion): The License field contains a suspicious Base64-encoded string instead of a normal license URL or name — this immediately stands out as the hidden data.

```bash
exiftool cat.jpg
```

**Expected:** Output (relevant portion): The License field contains a suspicious Base64-encoded string instead of a normal license URL or name — this immediately stands out as the hidden data.

### analysis: 3.2 Inspect Metadata with exiftool (command 2)

Output (relevant portion): The License field contains a suspicious Base64-encoded string instead of a normal license URL or name — this immediately stands out as the hidden data.

Documented artifact:
XMP Toolkit     : Image::ExifTool 10.80
License         : cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9
Rights          : PicoCTF
Copyright Notice: PicoCTF

**Expected:** Output (relevant portion): The License field contains a suspicious Base64-encoded string instead of a normal license URL or name — this immediately stands out as the hidden data.

### exploitation: 3.3 Decode the Base64 String

Output:

```bash
echo "cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9" | base64 -d
```

### exploitation: 3.3 Decode the Base64 String (command 2)

Output:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/information.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/information.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
