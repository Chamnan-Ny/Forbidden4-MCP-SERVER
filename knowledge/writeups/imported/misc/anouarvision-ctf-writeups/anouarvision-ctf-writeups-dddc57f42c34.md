# The Legend of the Hidden Code

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3568ABFFF5AD792A`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In the world of Hyrule, not everything is as it seems. Some secrets hide behind the facade just like a secret heart behind a wall of bricks. Don't just look; dig deep to find the truth.

## Concept

Genuine PNG file, no hidden files inside. binwalk reveals nothing interesting.

## Objective

Reproduce the documented solution for The Legend of the Hidden Code and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Initial File Analysis
- Step 2 — Metadata Analysis with Exiftool
- Step 2 — Metadata Analysis with Exiftool (command 2)

## Tools

file, binwalk, exiftool, dig

## Phases

### analysis: Step 1 — Initial File Analysis

Genuine PNG file, no hidden files inside. binwalk reveals nothing interesting.

```bash
file the_legend_of_hidden_code.png
the_legend_of_hidden_code.png: PNG image data, 833 x 1280, 8-bit/color RGBA, non-interlaced

binwalk the_legend_of_hidden_code.png
DECIMAL       HEXADECIMAL     DESCRIPTION
0             0x0             PNG image, 833 x 1280, 8-bit/color RGBA, non-interlaced
633           0x279           Zlib compressed data, compressed
```

**Expected:** reveals nothing interesting.

### analysis: Step 2 — Metadata Analysis with Exiftool

The hint suggests to "dig deep". In forensics, digging deep means looking at the file's metadata:

```bash
exiftool the_legend_of_hidden_code.png
```

### analysis: Step 2 — Metadata Analysis with Exiftool (command 2)

The hint suggests to "dig deep". In forensics, digging deep means looking at the file's metadata:

```bash
File Size         : 91 kB
Image Width       : 833
Image Height      : 1280
Color Type        : RGB with Alpha
User Comment      : flag{...}     ← !
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/ITASEC_2025/Misc/TheLegendOfTheHiddenCode/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
