# corruptedFile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F847AE6AAD143136`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/corruptedFile.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/corruptedFile.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoMini by CMU-Africa
**Difficulty:** 

## Description

Challenge Name: Corrupted file Category: Forensics Difficulty: Easy Platform: picoMini by CMU-Africa Author: YAHAYA MEDDY Date: 23-02-26

## Concept

Reproduce the documented solution for corruptedFile and recover the flag.

## Objective

Reproduce the documented solution for corruptedFile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 8/8 snippets parsed; none executed.

## Indicators

- 3.1 Download the File
- 3.1 Download the File (command 2)
- 3.2 Inspect File Header
- 3.3 Dump File to Editable Hex Format

## Tools

wget, file

## Phases

### analysis: 3.1 Download the File

The file is saved as:

```bash
wget /file
```

### analysis: 3.1 Download the File (command 2)

The file is saved as:

```bash
file.1
```

### analysis: 3.2 Inspect File Header

Output: The first bytes are: However, a valid JPEG should begin with: The extra 5C 78 (\x) is corrupting the file.

```bash
xxd file.1 | head
```

**Expected:** 00000000: 5c78 ffe0 0010 4a46 4946 0001 0100 0001
...
5C 78 FF E0
...
FF D8 FF E0

### exfiltration: 3.3 Dump File to Editable Hex Format

Perform the documented 3.3 Dump File to Editable Hex Format step.

```bash
xxd file.1 > file.hex
```

### analysis: 3.4 Edit the Header

Original first line: Modify it to: Save and exit.

```bash
nano file.hex
```

**Expected:** 00000000: 5c78 ffe0 0010 4a46 ...
...
00000000: ffd8 ffe0 0010 4a46 ...

### recon: 3.5 Reconstruct the File

Perform the documented 3.5 Reconstruct the File step.

```bash
xxd -r file.hex fixed.jpg
```

### analysis: 3.6 Verify File Type

Output: The file is now restored successfully.

```bash
file fixed.jpg
```

**Expected:** JPEG image data, JFIF standard 1.01

### analysis: 3.7 View the Image

After downloading or reconstructing locally: The image displays the flag.

```bash
open fixed.jpg
```

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/corruptedFile.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/corruptedFile.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
