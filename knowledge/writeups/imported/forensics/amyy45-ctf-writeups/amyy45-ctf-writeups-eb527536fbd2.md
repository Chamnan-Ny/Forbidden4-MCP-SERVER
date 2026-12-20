# canYouSee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73848A0507297458`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/canYouSee.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/canYouSee.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2024
**Difficulty:** 

## Description

Challenge Name: CanYouSee Category: Forensics Difficulty: Easy Platform: picoCTF 2024 Author: MUBARAK MIKAIL Date: 26-02-26

## Concept

Reproduce the documented solution for canYouSee and recover the flag.

## Objective

Reproduce the documented solution for canYouSee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download and Unzip the File
- 3.2 Inspect Metadata with exiftool
- 3.2 Inspect Metadata with exiftool (command 2)
- 3.3 Decode the Base64 String

## Tools

wget, strings, file, binwalk, exiftool, steghide, zsteg

## Phases

### analysis: 3.1 Download and Unzip the File

Output:

```bash
wget https://artifacts.picoctf.net/c_titan/5/unknown.zip
unzip unknown.zip
ls
```

**Expected:** ukn_reality.jpg  unknown.zip

### analysis: 3.2 Inspect Metadata with exiftool

Output (relevant portion): The Attribution URL field contains a suspicious Base64-encoded string — this is not a normal URL, which immediately stands out.

```bash
exiftool ukn_reality.jpg
```

**Expected:** Output (relevant portion): The Attribution URL field contains a suspicious Base64-encoded string — this is not a normal URL, which immediately stands out.

### analysis: 3.2 Inspect Metadata with exiftool (command 2)

Output (relevant portion): The Attribution URL field contains a suspicious Base64-encoded string — this is not a normal URL, which immediately stands out.

Documented artifact:
XMP Toolkit      : Image::ExifTool 11.88
Attribution URL  : cGljb0NURntNRTc0RDQ3QV9ISUREM05fNGRhYmRkY2J9Cg==
Image Width      : 4308
Image Height     : 2875
Megapixels       : 12.4

**Expected:** Output (relevant portion): The Attribution URL field contains a suspicious Base64-encoded string — this is not a normal URL, which immediately stands out.

### exploitation: 3.3 Decode the Base64 String

Output:

```bash
echo "cGljb0NURntNRTc0RDQ3QV9ISUREM05fNGRhYmRkY2J9Cg==" | base64 -d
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
- Path: `CTFs/Forensics/canYouSee.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/canYouSee.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
