---
id: challenge-electric-steel-stego-113613
name: Electric Steel (stego)
description: Check out this image DEADFACE left on one of their victims' machines. We tried a couple tools and they didn’t reveal anything. Take a look and see what you can find. You are given a .png file.
category: stego
triggers: [electric steel stego, image_steganography, 2023 deadface ctf, electric, steel, stego]
tools: [file, binwalk]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-db39784fddb2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Electric Steel (stego)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-db39784fddb2.json` (`TECH-68D27D7EDA074A0E`)
**Source validation:** `imported`

## When to use

- Electric Steel (stego)
- image_steganography
- 2023 Deadface CTF

## Steps

### 1. Solution

Use binwalk -e to extract files. Unzip the tar file to get the flag.

```bash
binwalk electric-steel.png

# DECIMAL       HEXADECIMAL     DESCRIPTION
# --------------------------------------------------------------------------------
# 0             0x0             PNG image, 1232 x 928, 8-bit/color RGB, non-interlaced
# 2767          0xACF           Zlib compressed data, default compression
# 1435378       0x15E6F2        TIFF image data, big-endian, offset of first image directory: 8
# 1435914       0x15E90A        Copyright string: "Copyright (c) 1998 Hewlett-Packard Company"
# 1467642       0x1664FA        gzip compressed data, from Unix, last modified: 2023-06-04 01:14:27
```

## Placeholders to review

`DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`, `RGB`, `TIFF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
