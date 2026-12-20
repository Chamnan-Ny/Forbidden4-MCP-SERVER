---
id: challenge-excellent-vista-367a21
name: Excellent Vista!
description: Solved by: @siunam 768 solves / 100 points Author: Yo_Yo_Bro Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: osint
triggers: [excellent vista, image_osint, downunderctf 2023, excellent, vista]
tools: [file, exiftool]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-8d46881c7728
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Excellent Vista!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8d46881c7728.json` (`TECH-923386E79689658A`)
**Source validation:** `imported`

## When to use

- Excellent Vista!
- image_osint
- DownUnderCTF 2023

## Steps

### 1. Find The Flag

In this challenge, we can download a file: In an image file, it's important that extracting the metadata of the file, as it might leaked some sensitive information, like GPS position: Nice! We found the GPS position where the image was taken! Let's convert that into Google Map format via ChatGPT: GPS position format: -29.5095361, 153.3595722 Then query with that GPS position in Google Map: Found it! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/osint/Excellent-Vista!)-[2023.09.04|22:59:51(HKT)]
└> file ExcellentVista.jpg
ExcellentVista.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=7, xresolution=2158, yresolution=2166, resolutionunit=2, GPS-Data], baseline, precision 8, 4032x3024, components 3
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2023/osint/Excellent-Vista!)-[2023.09.04|23:00:32(HKT)] └> exiftool ExcellentVista.jpg [...] GPS Version ID : {target_ip} GPS Latitude Ref : South GPS Longitude Ref : East GPS Altitude Ref : Above Sea Level GPS Speed Ref : km/h GPS Speed : 0 GPS Img Direction Ref : True North GPS Img Direction : 122.5013812 GPS Dest Bearing Ref : True North GPS Dest Bearing : 122.5013812 GPS Horizontal Positioning Error: 6.055886243 m [...] GPS Altitude : 70.5 m Above Sea Le

## Placeholders to review

`HKT`, `TIFF`, `GPS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
