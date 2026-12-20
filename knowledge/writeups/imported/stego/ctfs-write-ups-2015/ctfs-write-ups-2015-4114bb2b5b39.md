# CONFidence CTF Teaser A PNG Tale

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE1CA00943C0260D`
> Repository: ctfs/write-ups-2015
> Original path: confidence-ctf-teaser-2015/stegano/a-png-tale-200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/confidence-ctf-teaser-2015/stegano/a-png-tale-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Confidence CTF Teaser 2015
**Difficulty:** 

## Description

by polym Note: This writeup is based on This Writeup. We are given a 800x800 PNG picture that seemingly contains no hidden information on first sight: Examining the picture with common steganotools such as stegsolve or outguess and hexeditors, we also don't see anything obvious. However, PNG applies certain filters (more.source) before compression. There are several filter types that can be applied, such as None (byte 0x0), Sub (byte 0x1), Up (byte 0x2) etc. Bytes of these filter types can be used to hide information, i.e. the flag, in the PNG. In our case, we have to decompress the PNG IDAT chunk data and extract the filter type bytes from the decompressed data. This script does exactly tha

## Concept

by polym Note: This writeup is based on This Writeup. We are given a 800x800 PNG picture that seemingly contains no hidden information on first sight: Examining the picture with common steganotools such as stegsolve or outguess and hexeditors, we also don't see anything obvious. However, PNG applies certain filters (more.source) before compression. There are several filter types that can be applied, such as None (byte 0x0), Sub (byte 0x1), Up (byte 0x2) etc. Bytes of these filter types can be used to hide information, i.e. the flag, in the PNG. In our case, we have to decompress the PNG IDAT chunk data and extract the filter type bytes from the decompressed data. This script does exactly tha

## Objective

Reproduce the documented solution for CONFidence CTF Teaser A PNG Tale and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

by polym Note: This writeup is based on This Writeup. We are given a 800x800 PNG picture that seemingly contains no hidden information on first sight: Examining the picture with common steganotools such as stegsolve or outguess and hexeditors, we also don't see anything obvious. However, PNG applies certain filters (more.source) before compression. There are several filter types that can be applied, such as None (byte 0x0), Sub (byte 0x1), Up (byte 0x2) etc. Bytes of these filter types can be us

```bash
python png_filters.py hidden.png
PNG Signature: ('\x89', 'P', 'N', 'G', '\r', '\n', '\x1a', '\n')
Pos : 8
Type: IHDR
Size: 13
CRC : 5412913F

Pos : 33
Type: IDAT
Size: 10980
CRC : 98F96EEB

Pos : 11025
Type: IEND
Size: 0
CRC : AE426082

Data length in PNG file :  10980
Decompressed data length:  1920800
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `confidence-ctf-teaser-2015/stegano/a-png-tale-200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/confidence-ctf-teaser-2015/stegano/a-png-tale-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
