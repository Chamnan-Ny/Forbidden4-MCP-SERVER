# riddleRegistry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F8F32FEBD6CD9C6`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/riddleRegistry.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/riddleRegistry.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** picoMini by CMU-Africa
**Difficulty:** 

## Description

Challenge Name: Riddle Registry Category: Forensics Difficulty: Easy Platform: picoMini by CMU-Africa Author: PRINCE NIYONSHUTI N. Date: 23-02-26

## Concept

Reproduce the documented solution for riddleRegistry and recover the flag.

## Objective

Reproduce the documented solution for riddleRegistry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- 3.2 Extract Metadata Using exiftool
- 3.2 Extract Metadata Using exiftool (command 2)
- 3.3 Decode the Base64 Value
- 3.3 Decode the Base64 Value (command 2)

## Tools

strings, file, exiftool

## Phases

### exfiltration: 3.2 Extract Metadata Using exiftool

Output reveals: The Author field contains a suspicious Base64-encoded string.

```bash
exiftool confidential.pdf
```

**Expected:** Output reveals: The Author field contains a suspicious Base64-encoded string.

### exfiltration: 3.2 Extract Metadata Using exiftool (command 2)

Output reveals: The Author field contains a suspicious Base64-encoded string.

```bash
ExifTool Version Number  : 12.40
File Name                : confidential.pdf
File Size                : 178 KiB
PDF Version              : 1.7
Page Count               : 1
Producer                 : PyPDF2
Author                   : cGljb0NURntwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV9jOGY5MWQ2OH0=
```

**Expected:** Output reveals: The Author field contains a suspicious Base64-encoded string.

### exploitation: 3.3 Decode the Base64 Value

Or manually: Output: The flag was Base64 encoded and hidden in the Author metadata field! ✅

```bash
exiftool confidential.pdf | grep Author | awk -F': ' '{print $2}' | base64 -d ; echo
```

### exploitation: 3.3 Decode the Base64 Value (command 2)

Or manually: Output: The flag was Base64 encoded and hidden in the Author metadata field! ✅

```bash
echo "cGljb0NURntwdXp6bDNkX20zdGFkYXRhX2YwdW5kIV9jOGY5MWQ2OH0=" | base64 -d ; echo
```

### exploitation: 3.3 Decode the Base64 Value (command 3)

Or manually: Output: The flag was Base64 encoded and hidden in the Author metadata field! ✅

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/riddleRegistry.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/riddleRegistry.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
