# Binary Digits

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5556A8EC64D93FC`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: Forensics/binary_digits.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Forensics/binary_digits.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This file doesn't look like much... just a bunch of 1s and 0s. But maybe it's not just random noise. The goal is to recover meaningful data from the provided binary digit file.

## Concept

Opening the file shows a long sequence of binary digits: Since the file only contains 0 and 1, it strongly suggests the data represents binary encoded bytes. Computers store files as bytes (8 bits), so grouping the digits into 8-bit chunks may reconstruct the original file.

## Objective

Reproduce the documented solution for Binary Digits and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Exploit Script

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

Opening the file shows a long sequence of binary digits: Since the file only contains 0 and 1, it strongly suggests the data represents binary encoded bytes. Computers store files as bytes (8 bits), so grouping the digits into 8-bit chunks may reconstruct the original file.

**Expected:** 010101001010010101010101010...

### exploitation: Exploit Script

Running this script produces a file: Opening the image reveals the flag.

```python
bits = open("digits.bin").read()

# keep only binary digits
bits = ''.join(c for c in bits if c in "01")

# convert every 8 bits into a byte
data = bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))

# write reconstructed file
open("output.jpg", "wb").write(data)
```

**Expected:** output.jpg

## Lessons Learned

- Binary strings can represent raw file data
- Converting bitstreams back into bytes can recover hidden files
- Checking file headers after reconstruction often reveals the file type

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `Forensics/binary_digits.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/Forensics/binary_digits.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
