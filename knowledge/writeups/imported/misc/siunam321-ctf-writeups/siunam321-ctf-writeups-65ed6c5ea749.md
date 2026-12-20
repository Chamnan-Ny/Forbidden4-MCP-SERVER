# CATS!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B0F0467ADDA61BB`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2023/Misc/CATS!/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Misc/CATS!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** LA CTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 683 solves / 107 points

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 683 solves / 107 points

## Objective

Reproduce the documented solution for CATS! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file, exiftool

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a jpeg file: Now, we can use exiftool to view it's metadata: As you can see, we have lots of data. In the Location field, we see: *Lanai Cat Sanctuary*, which is the image's location! Let's google that: Right off the bat, we see this website: Hence, the flag is: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/CAT!)-[2023.02.11|12:15:00(HKT)]
└> file CATS.jpeg
CATS.jpeg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=12, manufacturer=Apple, model=iPhone SE (2nd generation), orientation=upper-right, xresolution=192, yresolution=200, resolutionunit=2, software=15.5, datetime=2022:06:17 12:52:05, hostcomputer=iPhone SE (2nd generation), GPS-Data], baseline, precision 8, 4032x3024, components 3
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/CAT!)-[2023.02.11|12:15:35(HKT)]
└> exiftool CATS.jpeg                                       
[...]
Sub-location                    : Lanai Cat Sanctuary
Province-State                  : HI
Country-Primary Location Code   : US
Country-Primary Location Name   : United States
[...]
Country Code                    : US
Location                        : Lanai Cat Sanctuary
Location Created City           : Lanai City
Location Created Country Code   : US
Location Created Country Name   : United States
Location Created Province State : HI
Location Created Sublocation    : Lanai Cat Sanctuary
City                            : Lanai City
Country                         : United States
State                           : HI
[...]
Thumbnail Image                 : (Binary data 11136 bytes, use -b option to extract)
GPS Latitude                    : 20 deg 47' 27.52" N
GPS Longitude                   : 156 deg 57' 50.03" W
GPS Latitude Ref                : N

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2023/Misc/CATS!/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Misc/CATS!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
