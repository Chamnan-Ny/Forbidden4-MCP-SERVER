# Excellent Vista!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-923386E79689658A`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2023/osint/Excellent-Vista!/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/osint/Excellent-Vista!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** DownUnderCTF 2023
**Difficulty:** 

## Description

Solved by: @siunam 768 solves / 100 points Author: Yo_Yo_Bro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 768 solves / 100 points Author: Yo_Yo_Bro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Excellent Vista! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find The Flag

## Tools

file, exiftool

## Phases

### flag_recovery: Find The Flag

In this challenge, we can download a file: In an image file, it's important that extracting the metadata of the file, as it might leaked some sensitive information, like GPS position: Nice! We found the GPS position where the image was taken! Let's convert that into Google Map format via ChatGPT: GPS position format: -29.5095361, 153.3595722 Then query with that GPS position in Google Map: Found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/osint/Excellent-Vista!)-[2023.09.04|22:59:51(HKT)]
└> file ExcellentVista.jpg
ExcellentVista.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=7, xresolution=2158, yresolution=2166, resolutionunit=2, GPS-Data], baseline, precision 8, 4032x3024, components 3
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/osint/Excellent-Vista!)-[2023.09.04|23:00:32(HKT)]
└> exiftool ExcellentVista.jpg         
[...]
GPS Version ID                  : {target_ip}
GPS Latitude Ref                : South
GPS Longitude Ref               : East
GPS Altitude Ref                : Above Sea Level
GPS Speed Ref                   : km/h
GPS Speed                       : 0
GPS Img Direction Ref           : True North
GPS Img Direction               : 122.5013812
GPS Dest Bearing Ref            : True North
GPS Dest Bearing                : 122.5013812
GPS Horizontal Positioning Error: 6.055886243 m
[...]
GPS Altitude                    : 70.5 m Above Sea Level
GPS Latitude                    : 29 deg 30' 34.33" S
GPS Longitude                   : 153 deg 21' 34.46" E
GPS Position                    : 29 deg 30' 34.33" S, 153 deg 21' 34.46" E

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2023/osint/Excellent-Vista!/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2023/osint/Excellent-Vista!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
