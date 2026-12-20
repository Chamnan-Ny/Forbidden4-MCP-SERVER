# CSAW QUALS 2015: flash-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8D4FA0FFD6597A4`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/forensics/flash-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/flash-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by polym We are given an img that we can either mount or view with FTK Imager. However, we can also apply strings to the image to get the flag: The flag is <REDACTED_FLAG>.

## Concept

by polym We are given an img that we can either mount or view with FTK Imager. However, we can also apply strings to the image to get the flag: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for CSAW QUALS 2015: flash-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file

## Phases

### analysis: Write-up

by polym We are given an img that we can either mount or view with FTK Imager. However, we can also apply strings to the image to get the flag: The flag is <REDACTED_FLAG>.

```bash
strings flash_c8429a430278283c0e571baebca3d139.img  | igrep flag
    Like to a vagabond flag upon the stream,
    Than was his loss, to course your flying flags
[...]
against the world in arms; the black flag waved night and day from the
Over the chair they had thrown a red flag, and to the back of it they
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/forensics/flash-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/forensics/flash-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
