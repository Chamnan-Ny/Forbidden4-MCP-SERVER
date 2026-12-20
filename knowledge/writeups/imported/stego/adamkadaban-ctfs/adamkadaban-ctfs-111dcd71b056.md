# OhSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49C54B67ECA6FEE4`
> Repository: Adamkadaban/CTFs
> Original path: 3.Boxes/TryHackMe/OhSINT/README.md
> Source: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/OhSINT/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Public tryhackme write-up for OhSINT.

## Concept

Reproduce the documented solution for OhSINT and recover the flag.

## Objective

Reproduce the documented solution for OhSINT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, exiftool

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
ExifTool Version Number         : 12.09
File Name                       : WindowsXP.jpg
Directory                       : .
File Size                       : 229 kB
File Modification Date/Time     : 2020:12:06 08:19:46-05:00
File Access Date/Time           : 2020:12:06 08:20:03-05:00
File Inode Change Date/Time     : 2020:12:06 08:20:00-05:00
File Permissions                : rw-r--r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
XMP Toolkit                     : Image::ExifTool 11.27
GPS Latitude                    : 54 deg 17' 41.27" N
GPS Longitude                   : 2 deg 15' 1.33" W
Copyright                       : OWoodflint
Image Width                     : 1920
Image Height                    : 1080
Encoding Process                : Baseline DCT, Huffman coding
Bits Per Sample                 : 8
Color Components                : 3
Y Cb Cr Sub Sampling            : YCbCr4:2:0 (2 2)
Image Size                      : 1920x1080
Megapixels                      : 2.1
GPS Latitude Ref                : North
GPS Longitude Ref               : West
GPS Position                    : 54 deg 17' 41.27" N, 2 deg 15' 1.33" W
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
UnileverWiFi
QoS: 7
type: infra
B4:5D:50:AA:86:41 ch:1
2017-10-10 - 2020-11-17

## Source

- Repository: `Adamkadaban/CTFs`
- Path: `3.Boxes/TryHackMe/OhSINT/README.md`
- Commit: `ea683463e77d8867fb31dae4cb4fa6dd3da68852`
- URL: https://github.com/Adamkadaban/CTFs/blob/ea683463e77d8867fb31dae4cb4fa6dd3da68852/3.Boxes/TryHackMe/OhSINT/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
