# Danakil Depression — PNG LSB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-660A267C87280468`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/stego/Danakil Depression — PNG LSB.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Danakil%20Depression%20—%20PNG%20LSB.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** —
**Difficulty:** 

## Description

A ZIP archive containing a PNG image themed on the Danakil Depression in Ethiopia. The flag is hidden with LSB (least significant bit) steganography and recovered with zsteg.

## Concept

A ZIP archive containing a PNG image themed on the Danakil Depression in Ethiopia. The flag is hidden with LSB (least significant bit) steganography and recovered with zsteg.

## Objective

Reproduce the documented solution for Danakil Depression — PNG LSB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Solution
- Solution (command 2)

## Tools

strings, file, exiftool, zsteg

## Phases

### recon: Reconnaissance

1. Unzip the provided file Extracts a single file: denakel.png (1595x1054, RGBA PNG). 2. Examine the image. Basic inspection (file, exiftool, strings) reveals nothing obvious. strings shows a fragment FBB{ but no full flag.

```bash
unzip denakel.zip
```

**Expected:** reveals nothing obvious.

### exploitation: Solution

1. Run zsteg (PNG LSB stego detector) Among many results, one line stands out: This is a base64-encoded string hidden in the least significant bits of the RGBA color channels. 2. Decode the base64 string Result:

```bash
zsteg denakel.png
```

**Expected:** b1,rgba,lsb,xy  .. text: "[REDACTED]"
...
[REDACTED]

### exploitation: Solution (command 2)

1. Run zsteg (PNG LSB stego detector) Among many results, one line stands out: This is a base64-encoded string hidden in the least significant bits of the RGBA color channels. 2. Decode the base64 string Result:

```bash
echo "[REDACTED]" | base64 -d
```

**Expected:** b1,rgba,lsb,xy  .. text: "[REDACTED]"
...
[REDACTED]

## Lessons Learned

- zsteg is the go-to tool for detecting LSB-embedded data in PNG images.
- Always check all bit planes and color channels when looking for stego.
- Base64 hidden in LSB is a common CTF technique.
- The same LSB-in-PNG technique appears with a manual extraction twist in [[Phishing Invoice — Email + PNG]].

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/stego/Danakil Depression — PNG LSB.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/stego/Danakil%20Depression%20—%20PNG%20LSB.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
