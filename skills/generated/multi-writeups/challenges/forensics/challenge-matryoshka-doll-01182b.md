---
id: challenge-matryoshka-doll-01182b
name: Matryoshka Doll
description: What's inside? By now you should know the gist of it: file, binwalk, strings (maybe), hexeditor
category: forensics
triggers: [matryoshka doll, general, unknown, matryoshka, doll]
tools: [strings, file, binwalk]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-88e1cdf9d267
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Matryoshka Doll

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-88e1cdf9d267.json` (`TECH-6987DCEE5B60BD46`)
**Source validation:** `imported`

## When to use

- Matryoshka Doll
- general
- Unknown

## Steps

### 1. The file

What's inside? By now you should know the gist of it: file, binwalk, strings (maybe), hexeditor

```bash
root@kali:~/CTFs/Picoctf-2021/matryoshka_doll-solved# file dolls.jpg
dolls.jpg: PNG image data, 594 x 1104, 8-bit/color RGBA, non-interlaced
root@kali:~/CTFs/Picoctf-2021/matryoshka_doll-solved# binwalk dolls.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 594 x 1104, 8-bit/color RGBA, non-interlaced
3226          0xC9A           TIFF image data, big-endian, offset of first image directory: 8
272492        0x4286C         Zip archive data, at least v2.0 to extract, compressed size: 378952, uncompressed size: 383937, name: base_images/2_c.jpg
651610        0x9F15A         End of Zip archive, footer length: 22
```

## Placeholders to review

`RGBA`, `DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`, `TIFF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
