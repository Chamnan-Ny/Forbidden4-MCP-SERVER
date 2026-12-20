# Symatrix

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75387ECEBB14361B`
> Repository: google/google-ctf
> Original path: 2023/quals/misc-symatrix/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-symatrix/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

The CIA has been tracking a group of hackers who communicate using PNG files embedded with a custom steganography algorithm. An insider spy was able to obtain the encoder, but it is not the original code. You have been tasked with reversing the encoder file and creating a decoder as soon as possible in order to read the most recent PNG file they have sent.

## Concept

The CIA has been tracking a group of hackers who communicate using PNG files embedded with a custom steganography algorithm. An insider spy was able to obtain the encoder, but it is not the original code. You have been tasked with reversing the encoder file and creating a decoder as soon as possible in order to read the most recent PNG file they have sent.

## Objective

Reproduce the documented solution for Symatrix and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reverse engineering
- Image manipulation

## Tools

python, file

## Phases

### exploitation: Solution

To reverse engineer the encoder file, you can use the following steps: 1. Open the encoder file in a text editor. 2. Look for comments starting with encoder.py. 3. Use the grep command to find all the lines of code that are commented. 4. Remove any duplicate lines of code. 5. Save the resulting text file as a Python script. 6. Analyze the Python script to understand how the encoder works. 7. Create a decoder script that is the inverse of the encoder script. If you look carefully the encoder.c is

**Expected:** return the binary string.

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/misc-symatrix/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/misc-symatrix/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
