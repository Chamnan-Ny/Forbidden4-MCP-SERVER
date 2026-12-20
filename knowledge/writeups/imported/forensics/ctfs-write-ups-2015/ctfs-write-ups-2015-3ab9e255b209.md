# EasyCTF 2015: Who is this god? (175)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-700AD2217EAFD7D1`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/who-is-this-god/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/who-is-this-god/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym We are given a picture of a tulip: The hint tells us to sharpen the picture, which we can do using ImageMagicks sharpen tool: We see a slight highlighted text in the upper left corner that spells out the flag, <REDACTED_FLAG>, which can be highlighted a bit more using a random color map by stegsolve: According to this writeup, we can use this forensic tool to see a better contrast without sharpening the image.

## Concept

by polym We are given a picture of a tulip: The hint tells us to sharpen the picture, which we can do using ImageMagicks sharpen tool: We see a slight highlighted text in the upper left corner that spells out the flag, <REDACTED_FLAG>, which can be highlighted a bit more using a random color map by stegsolve: According to this writeup, we can use this forensic tool to see a better contrast without sharpening the image.

## Objective

Reproduce the documented solution for EasyCTF 2015: Who is this god? (175) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym We are given a picture of a tulip: The hint tells us to sharpen the picture, which we can do using ImageMagicks sharpen tool: We see a slight highlighted text in the upper left corner that spells out the flag, <REDACTED_FLAG>, which can be highlighted a bit more using a random color map by stegsolve: According to this writeup, we can use this forensic tool to see a better contrast without sharpening the image.

```bash
convert tulip.png -sharpen 0x10 sharp_tulip.png
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/who-is-this-god/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/who-is-this-god/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
