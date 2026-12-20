# gloryOfTheGarden

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-716EDA1DCEF47370`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/gloryOfTheGarden.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/gloryOfTheGarden.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** picoCTF 2019
**Difficulty:** 

## Description

Challenge Name: Glory of the Garden Category: Forensics Difficulty: Easy Platform: picoCTF 2019 Author: JEDAVIS/DANNY Date: 26-02-26

## Concept

Reproduce the documented solution for gloryOfTheGarden and recover the flag.

## Objective

Reproduce the documented solution for gloryOfTheGarden and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download the File
- 3.2 Extract Readable Strings and Search for the Flag
- 3.2 Extract Readable Strings and Search for the Flag (command 2)
- 3.3 Alternative — Inspect Raw Bytes with xxd

## Tools

wget, strings, file, binwalk, exiftool

## Phases

### analysis: 3.1 Download the File

Perform the documented 3.1 Download the File step.

```bash
wget https://challenge-files.picoctf.net/c_fickle_tempest//garden.jpg
```

### flag_recovery: 3.2 Extract Readable Strings and Search for the Flag

Output: The flag was appended as plain ASCII text at the end of the JPEG file — completely invisible when the image is opened normally, but immediately revealed by strings.

```bash
strings garden.jpg | grep picoCTF
```

**Expected:** Output: The flag was appended as plain ASCII text at the end of the JPEG file — completely invisible when the image is opened normally, but immediately revealed by strings.

### flag_recovery: 3.2 Extract Readable Strings and Search for the Flag (command 2)

Output: The flag was appended as plain ASCII text at the end of the JPEG file — completely invisible when the image is opened normally, but immediately revealed by strings.

Documented artifact:
Here is a flag: <REDACTED_FLAG>

**Expected:** Output: The flag was appended as plain ASCII text at the end of the JPEG file — completely invisible when the image is opened normally, but immediately revealed by strings.

### analysis: 3.3 Alternative — Inspect Raw Bytes with xxd

This would show the flag in hex + ASCII representation at the end of the file, confirming it was simply appended after the image data.

```bash
xxd garden.jpg | tail -20
```

**Expected:** show the flag in hex + ASCII representation at the end of the file, confirming it was simply appended after the image data.

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/gloryOfTheGarden.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/gloryOfTheGarden.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
