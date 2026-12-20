---
id: challenge-cats-a8602c
name: CATS!
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 683 solves / 107 points
category: misc
triggers: [cats, general, la ctf 2023]
tools: [file, exiftool]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-65ed6c5ea749
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CATS!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-65ed6c5ea749.json` (`TECH-2B0F0467ADDA61BB`)
**Source validation:** `imported`

## When to use

- CATS!
- general
- LA CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a jpeg file: Now, we can use exiftool to view it's metadata: As you can see, we have lots of data. In the Location field, we see: *Lanai Cat Sanctuary*, which is the image's location! Let's google that: Right off the bat, we see this website: Hence, the flag is: Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/CAT!)-[2023.02.11|12:15:00(HKT)]
└> file CATS.jpeg
CATS.jpeg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=12, manufacturer=Apple, model=iPhone SE (2nd generation), orientation=upper-right, xresolution=192, yresolution=200, resolutionunit=2, software=15.5, datetime=2022:06:17 12:52:05, hostcomputer=iPhone SE (2nd generation), GPS-Data], baseline, precision 8, 4032x3024, components 3
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Misc/CAT!)-[2023.02.11|12:15:35(HKT)] └> exiftool CATS.jpeg [...] Sub-location : Lanai Cat Sanctuary Province-State : HI Country-Primary Location Code : US Country-Primary Location Name : United States [...] Country Code : US Location : Lanai Cat Sanctuary Location Created City : Lanai City Location Created Country Code : US Location Created Country Name : United States Location Created Province State : HI Location Created Sublocation : Lanai Cat Sanctuary City

## Placeholders to review

`CAT`, `HKT`, `CATS`, `TIFF`, `GPS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
