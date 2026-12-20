# EasyCTF 2015: Pixels (180)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91428E944F6C6313`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/pixels/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/pixels/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym This write-up is based on following write-ups: We are given two pictures: The hint tells us to do math on the pictures, meaning that we have to subtract, add, multiply or do other operations with the pixel values of both pictures. We can do that using ImageMagicks compose command with its different mathematical operators. Turns out, we need to use the difference operator: new.png: The flag is <REDACTED_FLAG>.

## Concept

by polym This write-up is based on following write-ups: We are given two pictures: The hint tells us to do math on the pictures, meaning that we have to subtract, add, multiply or do other operations with the pixel values of both pictures. We can do that using ImageMagicks compose command with its different mathematical operators. Turns out, we need to use the difference operator: new.png: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for EasyCTF 2015: Pixels (180) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym This write-up is based on following write-ups: We are given two pictures: The hint tells us to do math on the pictures, meaning that we have to subtract, add, multiply or do other operations with the pixel values of both pictures. We can do that using ImageMagicks compose command with its different mathematical operators. Turns out, we need to use the difference operator: new.png: The flag is <REDACTED_FLAG>.

```bash
convert mystery1.png mystery2.png -compose difference -composite -colorspace Gray new.png
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/pixels/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/pixels/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
