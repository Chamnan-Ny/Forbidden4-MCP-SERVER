# OpenToAll CTF 2015: Doggie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-727AA9387519BF87`
> Repository: ctfs/write-ups-2015
> Original path: opentoall-ctf-2015/forensics/doggie/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/doggie/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Opentoall CTF 2015
**Difficulty:** 

## Description

by polym We are given a dog PNG picture. Running pngcheck on the picture reveals that it is not a PNG, however: It's actually a JPEG: We can't find anything interesting using strings -a or binwalk, so we run exiftool on the file to get the metadata of the JPEG: We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag. Extracting the flag is possible through a quick bash cmd:

## Concept

by polym We are given a dog PNG picture. Running pngcheck on the picture reveals that it is not a PNG, however: It's actually a JPEG: We can't find anything interesting using strings -a or binwalk, so we run exiftool on the file to get the metadata of the JPEG: We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag. Extracting the flag is possible through a quick bash cmd:

## Objective

Reproduce the documented solution for OpenToAll CTF 2015: Doggie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, binwalk, exiftool, pngcheck

## Phases

### analysis: Write-up

by polym We are given a dog PNG picture. Running pngcheck on the picture reveals that it is not a PNG, however: It's actually a JPEG: We can't find anything interesting using strings -a or binwalk, so we run exiftool on the file to get the metadata of the JPEG: We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag. Extracting the flag is possible through a quick bash cmd:

```bash
pngcheck a038218191c05846099054a9f21ff22a.png
a038218191c05846099054a9f21ff22a.png  this is neither a PNG or JNG image nor a MNG stream
ERROR: a038218191c05846099054a9f21ff22a.png
```

**Expected:** We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag.

### analysis: Write-up (command 2)

by polym We are given a dog PNG picture. Running pngcheck on the picture reveals that it is not a PNG, however: It's actually a JPEG: We can't find anything interesting using strings -a or binwalk, so we run exiftool on the file to get the metadata of the JPEG: We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag. Extracting the flag is possible through a quick bash cmd:

```bash
file a038218191c05846099054a9f21ff22a.png
a038218191c05846099054a9f21ff22a.png: JPEG image data, JFIF standard 1.01
```

**Expected:** We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag.

### analysis: Write-up (command 3)

by polym We are given a dog PNG picture. Running pngcheck on the picture reveals that it is not a PNG, however: It's actually a JPEG: We can't find anything interesting using strings -a or binwalk, so we run exiftool on the file to get the metadata of the JPEG: We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag. Extracting the flag is possible through a quick bash cmd:

```bash
exiftool a038218191c05846099054a9f21ff22a.png
ExifTool Version Number         : 9.76
File Name                       : a038218191c05846099054a9f21ff22a.png
Directory                       : .
File Size                       : 790 kB
File Modification Date/Time     : 2015:02:27 11:43:41+01:00
File Access Date/Time           : 2015:03:09 11:16:02+01:00
File Inode Change Date/Time     : 2015:03:09 11:14:29+01:00
File Permissions                : rw-r--r--
File Type                       : JPEG
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
Resolution Unit                 : None
X Resolution                    : 1
Y Resolution                    : 1
XMP Toolkit                     : Image::ExifTool 9.76
Author                          : 00ffb.01039.011a9.013e3.013e8.00ffb.01590.015cb.8a461.8a612.8a6f3.8a8a0.b24ce.b2663.b2751.b2663.a2a23.a2a37.a272d.a2742.6d677.57092.57357.36515.5d538
Image Width                     : 1944
Image Height                    : 2904
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 1944x2904
```

**Expected:** We see a strange author and, after some time, see that these are specific hex positions in the JPEG that form the flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `opentoall-ctf-2015/forensics/doggie/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/forensics/doggie/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
