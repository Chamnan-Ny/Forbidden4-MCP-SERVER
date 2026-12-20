# Pragyan CTF 2015: What you see is what you get.

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A802010BD1D9409`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/stegano/what_you_see_is_what_you_get/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/what_you_see_is_what_you_get/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym using binwalk, we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.jpg and get a zip archive, which contains a txt file named usethis: So we use steghide to extract additional hidden data in the picture: We get the passphrase using strings -a stego\_50.jpg The passphrase to extract data using steghide is Delta\_Force\m/: The flag is PrAgyaNCTF_sTeg1_key.

## Concept

by polym using binwalk, we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.jpg and get a zip archive, which contains a txt file named usethis: So we use steghide to extract additional hidden data in the picture: We get the passphrase using strings -a stego\_50.jpg The passphrase to extract data using steghide is Delta\_Force\m/: The flag is PrAgyaNCTF_sTeg1_key.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: What you see is what you get. and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, binwalk, steghide

## Phases

### analysis: Write-up

by polym using binwalk, we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.jpg and get a zip archive, which contains a txt file named usethis: So we use steghide to extract additional hidden data in the picture: We get the passphrase using strings -a stego\_50.jpg The passphrase to extract data using steghide is Delta\_Force\m/: The flag is PrAgyaNCTF_sTeg1_key.

```bash
binwalk stego_50.jpg
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard  1.02
10541         0x292D          Zip archive data, at least v1.0 to extract, compressed size: 37,  uncompressed size: 37, name: "usethis"
10720         0x29E0          End of Zip archive
```

**Expected:** we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.

### analysis: Write-up (command 2)

by polym using binwalk, we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.jpg and get a zip archive, which contains a txt file named usethis: So we use steghide to extract additional hidden data in the picture: We get the passphrase using strings -a stego\_50.jpg The passphrase to extract data using steghide is Delta\_Force\m/: The flag is PrAgyaNCTF_sTeg1_key.

```bash
cat usethis
steghide.sourceforge.net/download.php
```

**Expected:** we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.

### analysis: Write-up (command 3)

by polym using binwalk, we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.jpg and get a zip archive, which contains a txt file named usethis: So we use steghide to extract additional hidden data in the picture: We get the passphrase using strings -a stego\_50.jpg The passphrase to extract data using steghide is Delta\_Force\m/: The flag is PrAgyaNCTF_sTeg1_key.

```bash
steghide extract -sf stego_50.jpg
Enter Passphrase:
```

**Expected:** we see that the provided picture contains a zip archive: We extract this archive using binwalk -e stego\_50.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/stegano/what_you_see_is_what_you_get/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/what_you_see_is_what_you_get/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
