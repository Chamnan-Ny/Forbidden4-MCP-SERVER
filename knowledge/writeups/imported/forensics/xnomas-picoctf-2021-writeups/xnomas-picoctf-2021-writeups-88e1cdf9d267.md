# Matryoshka Doll

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6987DCEE5B60BD46`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Matryoshka_doll/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Matryoshka_doll/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What's inside? By now you should know the gist of it: file, binwalk, strings (maybe), hexeditor

## Concept

What's inside? By now you should know the gist of it: file, binwalk, strings (maybe), hexeditor

## Objective

Reproduce the documented solution for Matryoshka Doll and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The file

## Tools

strings, file, binwalk

## Phases

### analysis: The file

What's inside? By now you should know the gist of it: file, binwalk, strings (maybe), hexeditor

```bash
root@kali:~/CTFs/Picoctf-2021/matryoshka_doll-solved# file dolls.jpg
dolls.jpg: PNG image data, 594 x 1104, 8-bit/color RGBA, non-interlaced
root@kali:~/CTFs/Picoctf-2021/matryoshka_doll-solved# binwalk dolls.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 594 x 1104, 8-bit/color RGBA, non-interlaced
3226          0xC9A           TIFF image data, big-endian, offset of first image directory: 8
272492        0x4286C         Zip archive data, at least v2.0 to extract, compressed size: 378952, uncompressed size: 383937, name: base_images/2_c.jpg
651610        0x9F15A         End of Zip archive, footer length: 22
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Matryoshka_doll/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Matryoshka_doll/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
