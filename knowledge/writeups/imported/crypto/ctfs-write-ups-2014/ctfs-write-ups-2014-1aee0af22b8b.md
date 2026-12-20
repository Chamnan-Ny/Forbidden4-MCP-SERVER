# ASIS Cyber Security Contest Quals 2014: Blocks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-508090A3DDBF6737`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/blocks/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/blocks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

After extracting the xz-compressed POSIX tar archive, we are given a file, stego_100_e62586adf1bcc7de668fa562955c0aa5f, which is a 361x361 (Factorization of 361: 19x19) pixel wide and high picture: We open the picture and see this: There are 19x19 black or white blocks, which are each again 19x19 pixels wide and high. We suggest that a black/white block represents a 0/1. Now we stegoanalyse this picture to notice any peculiarities using Stegsolve and find a hidden 19x19 block in the alpha channel (alpha plane 0): Xoring the binary representation of the original image with this alpha block using this script (source), we are getting the flag: flag = ASIS_08213db585ffe1c93c8f04622c319594

## Concept

After extracting the xz-compressed POSIX tar archive, we are given a file, stego_100_e62586adf1bcc7de668fa562955c0aa5f, which is a 361x361 (Factorization of 361: 19x19) pixel wide and high picture: We open the picture and see this: There are 19x19 black or white blocks, which are each again 19x19 pixels wide and high. We suggest that a black/white block represents a 0/1. Now we stegoanalyse this picture to notice any peculiarities using Stegsolve and find a hidden 19x19 block in the alpha channel (alpha plane 0): Xoring the binary representation of the original image with this alpha block using this script (source), we are getting the flag: flag = ASIS_08213db585ffe1c93c8f04622c319594

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Blocks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

After extracting the xz-compressed POSIX tar archive, we are given a file, stego_100_e62586adf1bcc7de668fa562955c0aa5f, which is a 361x361 (Factorization of 361: 19x19) pixel wide and high picture: We open the picture and see this: There are 19x19 black or white blocks, which are each again 19x19 pixels wide and high. We suggest that a black/white block represents a 0/1. Now we stegoanalyse this picture to notice any peculiarities using Stegsolve and find a hidden 19x19 block in the alpha channe

```bash
file stego_100_e62586adf1bcc7de668fa562955c0aa5f
stego_100_e62586adf1bcc7de668fa562955c0aa5f: PNG image data, 361 x 361, 8-bit/color RGBA, non-interlaced
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/blocks/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/blocks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
