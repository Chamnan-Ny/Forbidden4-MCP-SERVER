# Insomni'hack CTF 2015: Zoom In

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-053D868A14CE3920`
> Repository: ctfs/write-ups-2015
> Original path: insomni-hack-ctf-2015/forensic/zoom-in/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/forensic/zoom-in/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Insomni Hack CTF 2015
**Difficulty:** 

## Description

by fbonzon We are given this image: ExifTool reveals it contains a 47487 bytes thumbnail image. Let's extract it: A further metadata inspection with ExifTool reveals the thumbnail file itself contains a 26822 bytes thumbnail image. Extract it again: The flag is now visible but mirrored. Undo this effect with ImageMagick: Finally, the flag reads <REDACTED_FLAG>.

## Concept

by fbonzon We are given this image: ExifTool reveals it contains a 47487 bytes thumbnail image. Let's extract it: A further metadata inspection with ExifTool reveals the thumbnail file itself contains a 26822 bytes thumbnail image. Extract it again: The flag is now visible but mirrored. Undo this effect with ImageMagick: Finally, the flag reads <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Insomni'hack CTF 2015: Zoom In and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, exiftool

## Phases

### analysis: Write-up

by fbonzon We are given this image: ExifTool reveals it contains a 47487 bytes thumbnail image. Let's extract it: A further metadata inspection with ExifTool reveals the thumbnail file itself contains a 26822 bytes thumbnail image. Extract it again: The flag is now visible but mirrored. Undo this effect with ImageMagick: Finally, the flag reads <REDACTED_FLAG>.

```bash
exiftool -binary -ThumbnailImage zoomIn_3a3f6e35934021eca75b0abde70333a6.jpg > thumbnail_0.jpg
```

**Expected:** convert thumbnail_1.jpg -flop thumbnail_1_mirrored.jpg

### analysis: Write-up (command 2)

by fbonzon We are given this image: ExifTool reveals it contains a 47487 bytes thumbnail image. Let's extract it: A further metadata inspection with ExifTool reveals the thumbnail file itself contains a 26822 bytes thumbnail image. Extract it again: The flag is now visible but mirrored. Undo this effect with ImageMagick: Finally, the flag reads <REDACTED_FLAG>.

```bash
exiftool -binary -ThumbnailImage thumbnail_0.jpg > thumbnail_1.jpg
```

**Expected:** convert thumbnail_1.jpg -flop thumbnail_1_mirrored.jpg

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `insomni-hack-ctf-2015/forensic/zoom-in/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/forensic/zoom-in/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
