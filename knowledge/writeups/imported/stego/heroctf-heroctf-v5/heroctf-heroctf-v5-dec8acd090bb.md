# PNG-G

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-486BAB91C685ECEA`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Steganography/PNG-G/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/PNG-G/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Don't let appearances fool you. Good luck! Format : Hero{} Author : Thibz

## Concept

Don't let appearances fool you. Good luck! Format : Hero{} Author : Thibz

## Objective

Reproduce the documented solution for PNG-G and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

file, exiftool

## Phases

### analysis: Write up

The challenge is about a PNG file. The first thing to do is to check the file with file command. The description of the challenge says "Don't let appearances fool you". So we can assume that the file is not a PNG file. Let's check its metadata with exiftool command. Indeed, the file is not a PNG file but an APNG file. We can use apng2gif command to extract the frames of the APNG file. This steganography technique is based on the fact that it takes 1000 seconds to go from the first frame to the s

```bash
file pngg.png
pngg.png: PNG image data, 500 x 500, 8-bit/color RGB, non-interlaced
```

### analysis: Write up (command 2)

The challenge is about a PNG file. The first thing to do is to check the file with file command. The description of the challenge says "Don't let appearances fool you". So we can assume that the file is not a PNG file. Let's check its metadata with exiftool command. Indeed, the file is not a PNG file but an APNG file. We can use apng2gif command to extract the frames of the APNG file. This steganography technique is based on the fact that it takes 1000 seconds to go from the first frame to the s

```bash
exiftool pngg.png
ExifTool Version Number         : 12.40
File Name                       : pngg.png
Directory                       : .
File Size                       : 500 KiB
File Modification Date/Time     : 2023:05:11 12:36:24+02:00
File Access Date/Time           : 2023:05:11 12:38:26+02:00
File Inode Change Date/Time     : 2023:05:11 12:38:25+02:00
File Permissions                : -rw-rw-r--
File Type                       : APNG
File Type Extension             : png
MIME Type                       : image/apng
Image Width                     : 500
Image Height                    : 500
Bit Depth                       : 8
Color Type                      : RGB
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
Animation Frames                : 2
Animation Plays                 : 30
Transparency                    : 0 0 16
Image Size                      : 500x500
Megapixels                      : 0.250
```

### analysis: Write up (command 3)

The challenge is about a PNG file. The first thing to do is to check the file with file command. The description of the challenge says "Don't let appearances fool you". So we can assume that the file is not a PNG file. Let's check its metadata with exiftool command. Indeed, the file is not a PNG file but an APNG file. We can use apng2gif command to extract the frames of the APNG file. This steganography technique is based on the fact that it takes 1000 seconds to go from the first frame to the s

```bash
apng2gif pngg.png
APNG Disassembler 2.9

Reading 'pngg.png'...
extracting frame 1 of 2
extracting frame 2 of 2
all done
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Steganography/PNG-G/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/PNG-G/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
