# flag79, (Stego, 69 solves, 50p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3683E206EF0EF4FB`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_eyes_open_ctf/stego_flag79/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_eyes_open_ctf/stego_flag79/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** 2023 Eyes Open CTF
**Difficulty:** 

## Description

The image is a white square. I did the usual stego tricks (file, exiftool, strings, binwalk) with no success. I opened the image using StegOnline and found a QR code. When you go to the link the flag page appears only for a second then you get spam pages. I contacted the CTF to see if something was wrong with the challenge but they said it was a part of it. I was finally able to get out of the spam pages and see the flag.

## Concept

The image is a white square. I did the usual stego tricks (file, exiftool, strings, binwalk) with no success. I opened the image using StegOnline and found a QR code. When you go to the link the flag page appears only for a second then you get spam pages. I contacted the CTF to see if something was wrong with the challenge but they said it was a part of it. I was finally able to get out of the spam pages and see the flag.

## Objective

Reproduce the documented solution for flag79, (Stego, 69 solves, 50p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, exiftool

## Phases

### exploitation: Solution

The image is a white square. I did the usual stego tricks (file, exiftool, strings, binwalk) with no success. I opened the image using StegOnline and found a QR code. When you go to the link the flag page appears only for a second then you get spam pages. I contacted the CTF to see if something was wrong with the challenge but they said it was a part of it. I was finally able to get out of the spam pages and see the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_eyes_open_ctf/stego_flag79/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_eyes_open_ctf/stego_flag79/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
