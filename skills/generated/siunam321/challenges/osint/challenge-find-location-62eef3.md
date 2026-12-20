---
id: challenge-find-location-62eef3
name: Find location
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: osint
triggers: [find location, image_osint, vu cyberthon 2023, find, location]
tools: [wget, file, exiftool]
artifacts: [.jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-00ed7ac9d18d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Find location

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-00ed7ac9d18d.json` (`TECH-C7E2F527E72C81B8`)
**Source validation:** `imported`

## When to use

- Find location
- image_osint
- VU Cyberthon 2023

## Steps

### 1. Find the flag

In this challenge, we there's an image file: Let's download it: Now, we can use exiftool to view it's metadata: We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:23:52(HKT)]
└> wget https://vuknf.file.core.windows.net/vucyberthon2023/Location.jpeg\?sv\=2021-10-04\&st\=2023-02-20T12%3A21%3A10Z\&se\=2024-02-21T12%3A21%3A00Z\&sr\=f\&sp\=r\&sig\=8wpC74vfb64zxWKobYWFM48WN9FtIzbW0rhvgSXTCfI%3D
┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:24:30(HKT)]
└> mv Location.jpeg\?sv=2021-10-04\&st=2023-02-20T12:21:10Z\&se=2024-02-21T12:21:00Z\&sr=f\&sp=r\&sig=8wpC74vfb64zxWKobYWFM48WN9FtIzbW0rhvgSXTCfI= Location.jpeg
```

**Expected:** ┌[siunam♥earth]-(~/ctf/VU-Cyberthon-2023/OSINT/Find-location)-[2023.02.25|15:24:42(HKT)] └> exiftool Location.jpeg [...] X Resolution : 1 Y Resolution : 1 XMP Toolkit : FILE Location : <REDACTED_FLAG>

## Placeholders to review

`OSINT`, `HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
