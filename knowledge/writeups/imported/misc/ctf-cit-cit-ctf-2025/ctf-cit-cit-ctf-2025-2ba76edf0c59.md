# sw0906

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1783F8745040B525`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: steg/sw0906/sw0906.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/steg/sw0906/sw0906.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

For this challenge, if you run exiftool yoda you will see the following warning which tells you the file is a JPEG: Using a tool like ghex you can also see the endianness of the file is swapped. From there, you can either write a script, use CyberChef to render the image, or use a quick one-liner command. To solve this challenge using CyberChef, use the following recipes in this exact order: To Hex > Swap Endianness > Render Image Upon doing so you will see the image of LEGO Yoda which contains the flag. To Solve using a one-liner command: hexdump -v -e '1/4 "%08x"' -e '"\n"' yoda | xxd -r -p > yoda.jpg Once you open the outputted image, you will see the flag

## Concept

For this challenge, if you run exiftool yoda you will see the following warning which tells you the file is a JPEG: Using a tool like ghex you can also see the endianness of the file is swapped. From there, you can either write a script, use CyberChef to render the image, or use a quick one-liner command. To solve this challenge using CyberChef, use the following recipes in this exact order: To Hex > Swap Endianness > Render Image Upon doing so you will see the image of LEGO Yoda which contains the flag. To Solve using a one-liner command: hexdump -v -e '1/4 "%08x"' -e '"\n"' yoda | xxd -r -p > yoda.jpg Once you open the outputted image, you will see the flag

## Objective

Reproduce the documented solution for sw0906 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, exiftool, cyberchef

## Phases

### exploitation: Solution

For this challenge, if you run exiftool yoda you will see the following warning which tells you the file is a JPEG: Using a tool like ghex you can also see the endianness of the file is swapped. From there, you can either write a script, use CyberChef to render the image, or use a quick one-liner command. To solve this challenge using CyberChef, use the following recipes in this exact order: To Hex > Swap Endianness > Render Image Upon doing so you will see the image of LEGO Yoda which contains

**Expected:** Processing JPEG-like data after unknown 1-byte header

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `steg/sw0906/sw0906.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/steg/sw0906/sw0906.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
