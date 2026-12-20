---
id: challenge-weird-0cf85c
name: Weird
description: This file was supposed to contain a secret message but it looks like just a blank page. Something weird is going on here.
category: stego
triggers: [weird, metadata_analysis, ritsec ctf 2023]
tools: [file, exiftool]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-ed9dd9560e2c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Weird

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ed9dd9560e2c.json` (`TECH-240EC9DFC00D5182`)
**Source validation:** `imported`

## When to use

- Weird
- metadata_analysis
- RITSEC CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a PNG image file. First, we can try to read it's metadata via exiftool: However, nothing interesting. Then, I decided to upload that image to aperisolve.fr, which is an online tool to solve steganography challenge: Boom! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/Weird)-[2023.04.02|19:23:17(HKT)]
└> file blank.png
blank.png: PNG image data, 600 x 600, 8-bit/color RGBA, non-interlaced
```

**Expected:** ┌[siunam♥earth]-(~/ctf/RITSEC-CTF-2023/Steganography/Weird)-[2023.04.02|19:23:23(HKT)] └> exiftool blank.png ExifTool Version Number : 12.57 File Name : blank.png [...]

## Placeholders to review

`RITSEC`, `HKT`, `RGBA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
