# CTF Forensics - Image Steganography - ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A630C842274D7767`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#imagemagick-append-puzzle-stitching-gaps-solver-x-mas-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Disk image contains N puzzle-piece PNGs carved out by foremost or scalpel. Stitch all pieces horizontally with ImageMagick convert +append, then feed the strip to the gaps jigsaw solver (https://github.com/nemanja-m/gaps) with the known piece size (often stored in EXIF) to auto-reassemble.

## Concept

Apply the documented ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Disk image contains N puzzle-piece PNGs carved out by foremost or scalpel. Stitch all pieces horizontally with ImageMagick convert +append, then feed the strip to the gaps jigsaw s
- ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

## Tools

exiftool, foremost

## Phases

### analysis: Recognize ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

Disk image contains N puzzle-piece PNGs carved out by foremost or scalpel. Stitch all pieces horizontally with ImageMagick convert +append, then feed the strip to the gaps jigsaw solver (https://github.com/nemanja-m/gaps) with the known piece size (often stored in EXIF) to auto-reassemble.

### exploitation: ImageMagick +append Puzzle Stitching + gaps Solver (X-MAS CTF 2018)

Apply the documented imagemagick +append puzzle stitching + gaps solver (x-mas ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
foremost -t png -i disk.img -o pieces
convert +append pieces/*.png strip.png
gaps --image=strip.png --size=273
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#imagemagick-append-puzzle-stitching-gaps-solver-x-mas-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
