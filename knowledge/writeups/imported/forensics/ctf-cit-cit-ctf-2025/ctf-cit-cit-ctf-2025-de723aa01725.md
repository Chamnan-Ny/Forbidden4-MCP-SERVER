# Bits 'n Pieces

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA04D4A62E0E9E45`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: forensics/bits_n_pieces/bits_n_pieces.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/bits_n_pieces/bits_n_pieces.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

The challenge-related file is bitmap cache from a Remote Desktop session on Windows. Running a tool such as BMC-tools will output the .bmp files from the cache. From there, using a tool such as RDPieces you can piece the images together like a puzzle and get the flag from the command prompt that was open in the system. Alternatively, by just scrolling through all the .bmp files you can get an idea of what the text is displaying and piece the flag together by simply browsing the image previews in the output folder.

## Concept

The challenge-related file is bitmap cache from a Remote Desktop session on Windows. Running a tool such as BMC-tools will output the .bmp files from the cache. From there, using a tool such as RDPieces you can piece the images together like a puzzle and get the flag from the command prompt that was open in the system. Alternatively, by just scrolling through all the .bmp files you can get an idea of what the text is displaying and piece the flag together by simply browsing the image previews in the output folder.

## Objective

Reproduce the documented solution for Bits 'n Pieces and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The challenge-related file is bitmap cache from a Remote Desktop session on Windows. Running a tool such as BMC-tools will output the .bmp files from the cache. From there, using a tool such as RDPieces you can piece the images together like a puzzle and get the flag from the command prompt that was open in the system. Alternatively, by just scrolling through all the .bmp files you can get an idea of what the text is displaying and piece the flag together by simply browsing the image previews in

**Expected:** output the .

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `forensics/bits_n_pieces/bits_n_pieces.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/bits_n_pieces/bits_n_pieces.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
