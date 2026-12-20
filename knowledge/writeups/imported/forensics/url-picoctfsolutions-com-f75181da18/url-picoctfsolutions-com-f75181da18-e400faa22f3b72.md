# Operation Orchid picoCTF 2022 Solution - picoctf 2022 operation orchid

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18953F5E0A8A0E57`
> Repository: url/picoctfsolutions-com-f75181da18
> Original path: https://picoctfsolutions.com/picoctf-2022-operation-orchid
> Source: https://picoctfsolutions.com/picoctf-2022-operation-orchid
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Flag.txt was encrypted into flag.txt.enc using OpenSSL AES256. Use Sleuth Kit to browse the disk image, find the encrypted file and .ash_history, then decrypt the file using the password from .ash_history.

## Concept

Flag.txt was encrypted into flag.txt.enc using OpenSSL AES256. Use Sleuth Kit to browse the disk image, find the encrypted file and .ash_history, then decrypt the file using the password from .ash_history.

## Objective

Apply the documented picoctf 2022 operation orchid technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag.txt was encrypted into flag.txt.enc using OpenSSL AES256. Use Sleuth Kit to browse the disk image, find the encrypted file and .ash_history, then decrypt the file using the pa
- picoctf 2022 operation orchid

## Tools

file, openssl, sleuthkit

## Phases

### analysis: Recognize picoctf 2022 operation orchid

Flag.txt was encrypted into flag.txt.enc using OpenSSL AES256. Use Sleuth Kit to browse the disk image, find the encrypted file and .ash_history, then decrypt the file using the password from .ash_history.

### exploitation: picoctf 2022 operation orchid

Apply the documented picoctf 2022 operation orchid technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 disk.flag.img.gz

### analysis: picoctf 2022 operation orchid (implementation 2)

Apply the documented picoctf 2022 operation orchid technique with challenge-specific parameters and inspect the result.

**Expected:** mmls
 disk.flag.img

### analysis: picoctf 2022 operation orchid (implementation 3)

Apply the documented picoctf 2022 operation orchid technique with challenge-specific parameters and inspect the result.

**Expected:** fls
 -r
 -o
 
 disk.flag.img
 |
 grep
 -E
 'flag|ash_history'

## Source

- Repository: `url/picoctfsolutions-com-f75181da18`
- Path: `https://picoctfsolutions.com/picoctf-2022-operation-orchid`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-operation-orchid

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
