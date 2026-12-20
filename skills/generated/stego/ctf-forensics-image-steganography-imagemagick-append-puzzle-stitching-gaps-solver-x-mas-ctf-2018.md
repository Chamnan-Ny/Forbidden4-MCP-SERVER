---
id: ctf-forensics-image-steganography-imagemagick-append-puzzle-stitching-gaps-solver-x-mas-ctf-2018
name: CTF Forensics - Image Steganography - ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)
description: Disk image contains N puzzle-piece PNGs carved out by foremost or scalpel. Stitch all pieces horizontally with ImageMagick convert +append, then feed the strip to the gaps jigsaw solver (https://github.com/nemanja-m/gaps) with the known piece size (often stored in EXIF) to auto-reassemble.
category: stego
triggers: [imagemagick +append puzzle stitching + gaps solver x-mas ctf, metadata_analysis, steganography, ctf, forensics, image, imagemagick, append, puzzle, stitching]
tools: [exiftool, foremost]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-203f152e935318
source_type: technique
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Forensics - Image Steganography - ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-203f152e935318.json` (`TECH-A630C842274D7767`)
**Source validation:** `imported`

## When to use

- ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)
- metadata_analysis
- steganography

## Steps

### 1. Recognize ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

Disk image contains N puzzle-piece PNGs carved out by foremost or scalpel. Stitch all pieces horizontally with ImageMagick convert +append, then feed the strip to the gaps jigsaw solver (https://github.com/nemanja-m/gaps) with the known piece size (often stored in EXIF) to auto-reassemble.

### 2. ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

Apply the documented imagemagick +append puzzle stitching + gaps solver (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
foremost -t png -i disk.img -o pieces
convert +append pieces/*.png strip.png
gaps --image=strip.png --size=273
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
