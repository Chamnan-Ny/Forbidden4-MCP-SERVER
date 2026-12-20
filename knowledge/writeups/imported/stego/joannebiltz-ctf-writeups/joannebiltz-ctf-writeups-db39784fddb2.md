# Electric Steel (stego)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68D27D7EDA074A0E`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/stego_electric_steel/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_electric_steel/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

Check out this image DEADFACE left on one of their victims' machines. We tried a couple tools and they didn’t reveal anything. Take a look and see what you can find. You are given a .png file.

## Concept

Check out this image DEADFACE left on one of their victims' machines. We tried a couple tools and they didn’t reveal anything. Take a look and see what you can find. You are given a .png file.

## Objective

Reproduce the documented solution for Electric Steel (stego) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, binwalk

## Phases

### exploitation: Solution

Use binwalk -e to extract files. Unzip the tar file to get the flag.

```bash
binwalk electric-steel.png

# DECIMAL       HEXADECIMAL     DESCRIPTION
# --------------------------------------------------------------------------------
# 0             0x0             PNG image, 1232 x 928, 8-bit/color RGB, non-interlaced
# 2767          0xACF           Zlib compressed data, default compression
# 1435378       0x15E6F2        TIFF image data, big-endian, offset of first image directory: 8
# 1435914       0x15E90A        Copyright string: "Copyright (c) 1998 Hewlett-Packard Company"
# 1467642       0x1664FA        gzip compressed data, from Unix, last modified: 2023-06-04 01:14:27
```

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/stego_electric_steel/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_electric_steel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
