# Decode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16E3712F9B9DAAF1`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The hint is already a compass: "It's not what it seems". The most eye-catching element in the image is a decoy, and the real information is hidden in a detail that's easy to overlook.

## Concept

The file is a genuine PNG, no hidden files inside, nothing unusual in the metadata. Standard analysis leads nowhere.

## Objective

Reproduce the documented solution for Decode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Initial File Analysis
- Step 2 — The Decoy: The Large QR
- Step 3 — The Hidden QR
- Step 3 — The Hidden QR (command 2)

## Tools

file, binwalk, exiftool

## Phases

### analysis: Step 1 — Initial File Analysis

The file is a genuine PNG, no hidden files inside, nothing unusual in the metadata. Standard analysis leads nowhere.

```bash
file decode.png
decode.png: PNG image data, 3375 x 3375, 8-bit/color RGBA, non-interlaced

xxd decode.png | head -1
00000000: 8950 4e47 0d0a 1a0a 0000 000d 4948 4452  .PNG........IHDR

exiftool decode.png
File Size         : 8.4 MB
Image Width       : 3375
Image Height      : 3375
Color Type        : RGB with Alpha
Creator Tool      : Canva (Renderer)
Title             : Untitled (Instagram Post) - 1

binwalk decode.png
DECIMAL       HEXADECIMAL     DESCRIPTION
0             0x0             PNG image, 3375 x 3375, 8-bit/color RGBA, non-interlaced
1274          0x4FA           Zlib compressed data, default compression
```

### analysis: Step 2 — The Decoy: The Large QR

The image shows a large QR code overlaid on a lighthouse at sunset. The first instinct is to decode it, and that's exactly what the challenge wants you to do. Decoding the large QR with any reader gives: Nothing useful. It's a decorative element added specifically to distract.

**Expected:** prova

### analysis: Step 3 — The Hidden QR

Inspecting the high-resolution image (3375x3375), in the bottom right corner there's a second, much smaller QR code, almost camouflaged with the background. Scanning the bottom right corner of the original image with a QR reader:

Documented artifact:
┌──────────────────────────────────────┐
│                                      │
│       [Large QR - decoy]             │
│                                      │
│                          ┌────┐      │
│                          │ QR │ ← !  │
│                          └────┘      │
└──────────────────────────────────────┘

### analysis: Step 3 — The Hidden QR (command 2)

Inspecting the high-resolution image (3375x3375), in the bottom right corner there's a second, much smaller QR code, almost camouflaged with the background. Scanning the bottom right corner of the original image with a QR reader:

Documented artifact:
flag{...}

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/ITASEC_2025/Misc/Decode/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
