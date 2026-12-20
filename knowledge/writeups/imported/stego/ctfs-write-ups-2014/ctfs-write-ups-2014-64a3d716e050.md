# tinyCTF 2014: Erik, Baleog and Olaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7D74737EDA5AB58`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/erik-baleog-and-olaf/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/erik-baleog-and-olaf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided stego100.zip file: The extracted stego100 file is a PNG image: Let’s run pngcheck on it: That hint URL is another image that looks the same: Let’s diff it with the original stego100.png image using ImageMagick’s compare command: diff.png reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

## Concept

Let’s extract the provided stego100.zip file: The extracted stego100 file is a PNG image: Let’s run pngcheck on it: That hint URL is another image that looks the same: Let’s diff it with the original stego100.png image using ImageMagick’s compare command: diff.png reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

## Objective

Reproduce the documented solution for tinyCTF 2014: Erik, Baleog and Olaf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, pngcheck

## Phases

### analysis: Write-up

Let’s extract the provided stego100.zip file: The extracted stego100 file is a PNG image: Let’s run pngcheck on it: That hint URL is another image that looks the same: Let’s diff it with the original stego100.png image using ImageMagick’s compare command: diff.png reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

```bash
unzip stego100.zip
Archive:  stego100.zip
  inflating: stego100
```

**Expected:** reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

### analysis: Write-up (command 2)

Let’s extract the provided stego100.zip file: The extracted stego100 file is a PNG image: Let’s run pngcheck on it: That hint URL is another image that looks the same: Let’s diff it with the original stego100.png image using ImageMagick’s compare command: diff.png reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

```bash
file stego100
stego100: PNG image data, 640 x 480, 8-bit/color RGB, non-interlaced
```

**Expected:** reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

### analysis: Write-up (command 3)

Let’s extract the provided stego100.zip file: The extracted stego100 file is a PNG image: Let’s run pngcheck on it: That hint URL is another image that looks the same: Let’s diff it with the original stego100.png image using ImageMagick’s compare command: diff.png reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

```bash
pngcheck -f -v -7 stego100.png
File: stego100.png (26857 bytes)
  chunk IHDR at offset 0x0000c, length 13
    640 x 480 image, 24-bit RGB, non-interlaced
  chunk IDAT at offset 0x00025, length 26753
    zlib: deflated, 32K window, maximum compression
  chunk tEXt at offset 0x068b2, length 35, keyword: hint
    http://i.imgur.com/22kUrzm.png
  chunk IEND at offset 0x068e1, length 0
No errors detected in stego100.png (4 chunks, 97.1% compression).
```

**Expected:** reveals a QR code: Decoding the QR code gives <REDACTED_FLAG>, which is the flag.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/erik-baleog-and-olaf/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/erik-baleog-and-olaf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
