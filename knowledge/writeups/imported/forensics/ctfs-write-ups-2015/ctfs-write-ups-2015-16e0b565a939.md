# PlaidCTF CTF 2015: Unknown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-799CD39019B02151`
> Repository: ctfs/write-ups-2015
> Original path: plaidctf-2015/forensics/unknown/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/forensics/unknown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** PlaidCTF 2015
**Difficulty:** 

## Description

by polym We are given a file that contains formatted data: Searching for begindata raster, we find that this file is ATK raster image data, which is known as Andrew Formats or CMU Bitmaps as explained here. Searching for convert atk to png or convert atk to bmp leads us to this tool, which we install on a virtual machine. Now we can convert the data from the .atk or .cmu format to .png: Afterwards, we get the flag in an image: The flag is <REDACTED_FLAG>.

## Concept

by polym We are given a file that contains formatted data: Searching for begindata raster, we find that this file is ATK raster image data, which is known as Andrew Formats or CMU Bitmaps as explained here. Searching for convert atk to png or convert atk to bmp leads us to this tool, which we install on a virtual machine. Now we can convert the data from the .atk or .cmu format to .png: Afterwards, we get the flag in an image: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for PlaidCTF CTF 2015: Unknown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by polym We are given a file that contains formatted data: Searching for begindata raster, we find that this file is ATK raster image data, which is known as Andrew Formats or CMU Bitmaps as explained here. Searching for convert atk to png or convert atk to bmp leads us to this tool, which we install on a virtual machine. Now we can convert the data from the .atk or .cmu format to .png: Afterwards, we get the flag in an image: The flag is <REDACTED_FLAG>.

```bash
cat unknown_2348c21020c876be4ae7d9eb19f8500a
\begindata{raster,1}
2 0 65536 65536 0 0 640 400
bits 1 640 400
5a5c0b2f620b86f56c220475ab06266540dc7a04d980a3111a8008526d2a828130g!08422580010240a01441h084124010861700212g018022208dg07g0401c00bg0e4032089232g80g82 |
4534gc6458010g0108200881g89a008g45111201c84003400480gb0308e80480520123422b0020408b180a403g!49g483802c3010c284248g145002118087g08g02040848g10080d6508 |
[...]
02hc286h9301e008hc850090282g8240g36a0281c02a010g4080!02424d013023g0851c2g04019bga19a42052010g24441004gf410048022h84805003gd50431h40a052 |
30214a30019092201c10840790g351282043482108045g26h8a1b1c104448501052!400c4c9002030c20b0a0c091040998g0cg1cc428g0803044044a00cc3318720g02g3002c0g240208 |
400819e6!800524!804480041820244104020b0380242606i32800cg80c00a8641a080bc6020c504g044821026501880c5ag0bg02gae230a1280g084c48902460g01031802g25h |
\enddata{raster, 1}
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `plaidctf-2015/forensics/unknown/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/forensics/unknown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
