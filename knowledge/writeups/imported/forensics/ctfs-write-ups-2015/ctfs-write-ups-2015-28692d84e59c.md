# IceCTF 2015: Logoventures 2: Reloaded

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A47A903CF91310CB`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/forensics/logoventures-2-reloaded/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/logoventures-2-reloaded/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by polym We are given a jpg: Reading the metadata of this jpg using exiftool, the flag is revealed in the User Comment Exif Data Field: The flag is now_youre_thinking_with_exif.

## Concept

by polym We are given a jpg: Reading the metadata of this jpg using exiftool, the flag is revealed in the User Comment Exif Data Field: The flag is now_youre_thinking_with_exif.

## Objective

Reproduce the documented solution for IceCTF 2015: Logoventures 2: Reloaded and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, exiftool

## Phases

### analysis: Write-up

by polym We are given a jpg: Reading the metadata of this jpg using exiftool, the flag is revealed in the User Comment Exif Data Field: The flag is now_youre_thinking_with_exif.

```bash
exiftool logo.jpg
ExifTool Version Number         : 9.99
File Name                       : logo.jpg
Directory                       : .
File Size                       : 13 kB
File Modification Date/Time     : 2015:12:25 18:44:38+01:00
File Access Date/Time           : 2015:12:26 00:23:09+01:00
File Inode Change Date/Time     : 2015:12:25 18:44:38+01:00
File Permissions                : rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
Exif Byte Order                 : Little-endian (Intel, II)
Make                            : IceCTF
Camera Model Name               : 2015
Resolution Unit                 : inches
Y Cb Cr Positioning             : Centered
Exif Version                    : 0230
Components Configuration        : Y, Cb, Cr, -
User Comment                    : now_youre_thinking_with_exif
Flashpix Version                : 0100
Lens Make                       : The flag you're looking for is in another property...
Quality                         : 60%
XMP Toolkit                     : Adobe XMP Core 5.5-c021 79.155772, 2014/01/13-19:44:00
Creator Tool                    : Adobe Photoshop CC 2014 (Macintosh)
Instance ID                     : xmp.iid:BC4E26831D2211E582F697A30DCEE501
Document ID                     : xmp.did:BC4E26841D2211E582F697A30DCEE501
Derived From Instance ID        : xmp.iid:BC4E26811D2211E582F697A30DCEE501
Derived From Document ID        : xmp.did:BC4E26821D2211E582F697A30DCEE501
DCT Encode Version              : 100
APP14 Flags 0                   : [14], Encoded with Blend=1 downsampling
APP14 Flags 1                   : (none)
Color Transform                 : YCbCr
Image Width                     : 600
Image Height                    : 315
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:4:4 (1 1)
Image Size                      : 600x315
Megapixels                      : 0.189
```

**Expected:** revealed in the User Comment Exif Data Field: The flag is now_youre_thinking_with_exif.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/forensics/logoventures-2-reloaded/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/logoventures-2-reloaded/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
