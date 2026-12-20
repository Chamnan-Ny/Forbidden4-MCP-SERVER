# IceCTF-2016 : vape-nation-50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48F46F59FE7CFFDD`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/stego/vape-nation-50/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/stego/vape-nation-50/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

We are given a .PNG image file, which (to any casual CTF competitor) should suggest trying steganography. I ran a Python script called Stegpy with Linux (can also be run with Windows or Mac with Python installed) sudo ./stegpy -V vape_nation_7d550b3069428e39775f31e7299cd354c721459043cf1a077bb388f4f531d459.png Because no clear text appears normally, choose the Reversed colors view where the flag <REDACTED_FLAG> should be vary evident. The reversed colors option ensures the script is reading from the green channel, alluded to in the challenge description.

## Concept

We are given a .PNG image file, which (to any casual CTF competitor) should suggest trying steganography. I ran a Python script called Stegpy with Linux (can also be run with Windows or Mac with Python installed) sudo ./stegpy -V vape_nation_7d550b3069428e39775f31e7299cd354c721459043cf1a077bb388f4f531d459.png Because no clear text appears normally, choose the Reversed colors view where the flag <REDACTED_FLAG> should be vary evident. The reversed colors option ensures the script is reading from the green channel, alluded to in the challenge description.

## Objective

Reproduce the documented solution for IceCTF-2016 : vape-nation-50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python, file

## Phases

### analysis: Writeup

We are given a .PNG image file, which (to any casual CTF competitor) should suggest trying steganography. I ran a Python script called Stegpy with Linux (can also be run with Windows or Mac with Python installed) sudo ./stegpy -V vape_nation_7d550b3069428e39775f31e7299cd354c721459043cf1a077bb388f4f531d459.png Because no clear text appears normally, choose the Reversed colors view where the flag <REDACTED_FLAG> should be vary evident. The reversed colors option ensures the script is read

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/stego/vape-nation-50/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/stego/vape-nation-50/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
