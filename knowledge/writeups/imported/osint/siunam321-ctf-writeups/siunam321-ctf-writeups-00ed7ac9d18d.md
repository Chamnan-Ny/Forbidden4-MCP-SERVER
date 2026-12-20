# Find location

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7E2F527E72C81B8`
> Repository: siunam321/CTF-Writeups
> Original path: VU-Cyberthon-2023/OSINT/Find-location/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/OSINT/Find-location/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** VU Cyberthon 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Find location and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

wget, file, exiftool

## Phases

### flag_recovery: Find the flag

In this challenge, we there's an image file: Let's download it: Now, we can use exiftool to view it's metadata: We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:23:52(HKT)]
└> wget https://vuknf.file.core.windows.net/vucyberthon2023/Location.jpeg\?sv\=2021-10-04\&st\=2023-02-20T12%3A21%3A10Z\&se\=2024-02-21T12%3A21%3A00Z\&sr\=f\&sp\=r\&sig\=8wpC74vfb64zxWKobYWFM48WN9FtIzbW0rhvgSXTCfI%3D
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:24:30(HKT)]
└> mv Location.jpeg\?sv=2021-10-04\&st=2023-02-20T12:21:10Z\&se=2024-02-21T12:21:00Z\&sr=f\&sp=r\&sig=8wpC74vfb64zxWKobYWFM48WN9FtIzbW0rhvgSXTCfI= Location.jpeg
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:24:42(HKT)]
└> exiftool Location.jpeg 
[...]
X Resolution                    : 1
Y Resolution                    : 1
XMP Toolkit                     : FILE
Location                        : <REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `VU-Cyberthon-2023/OSINT/Find-location/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/VU-Cyberthon-2023/OSINT/Find-location/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
