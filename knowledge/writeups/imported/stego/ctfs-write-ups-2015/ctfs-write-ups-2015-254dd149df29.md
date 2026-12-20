# Th3Jackers CTF 2015: Private Eyes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AD8AFA6449DB53E`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/stegano/steg200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on a writeup by this persian writeup. By running file <REDACTED_HASH>, we see that we are given a JPG, which shows several pictures of arrows, QR codes, numbers etc in small tiles: Applying exiftool, binwalk or any steganography tools to it, we can't see anything suspicious hidden inside the JPG. The QR codes and the transparent QR code background seem to be decoys (red herrings) that we have to ignore. The solution to this problem is a ''hidden'' base64 code in these tiles: The base64 string is ZmxhZ3tuIWNldHJ5fQ98=, which decoded gives us the flag: The flag is <REDACTED_FLAG>. PS: The file name is md5(hellobitch). So nice...

## Concept

by polym This writeup is based on a writeup by this persian writeup. By running file <REDACTED_HASH>, we see that we are given a JPG, which shows several pictures of arrows, QR codes, numbers etc in small tiles: Applying exiftool, binwalk or any steganography tools to it, we can't see anything suspicious hidden inside the JPG. The QR codes and the transparent QR code background seem to be decoys (red herrings) that we have to ignore. The solution to this problem is a ''hidden'' base64 code in these tiles: The base64 string is ZmxhZ3tuIWNldHJ5fQ98=, which decoded gives us the flag: The flag is <REDACTED_FLAG>. PS: The file name is md5(hellobitch). So nice...

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: Private Eyes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, binwalk, exiftool

## Phases

### analysis: Write-up

by polym This writeup is based on a writeup by this persian writeup. By running file 0227597b75da424e4233f8b3c1873446, we see that we are given a JPG, which shows several pictures of arrows, QR codes, numbers etc in small tiles: Applying exiftool, binwalk or any steganography tools to it, we can't see anything suspicious hidden inside the JPG. The QR codes and the transparent QR code background seem to be decoys (red herrings) that we have to ignore. The solution to this problem is a ''hidden''

```bash
+bash-4.3$ base64 --decode <<< 'ZmxhZ3tuIWNldHJ5fQ98=' | xxd
0000000: 666c 6167 7b6e 2163 6574 7279 7d0f 7c    <REDACTED_FLAG>.|
```

**Expected:** we see that we are given a JPG, which shows several pictures of arrows, QR codes, numbers etc in small tiles: Applying exiftool, binwalk or any steganography tools to it, we can't see anything suspicious hidden inside the JPG.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/stegano/steg200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
