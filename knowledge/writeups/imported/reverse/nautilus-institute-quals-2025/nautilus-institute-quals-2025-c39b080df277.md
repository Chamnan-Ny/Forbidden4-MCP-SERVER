# nfuncs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-445CB4A112117D47`
> Repository: Nautilus-Institute/quals-2025
> Original path: nfuncs/README.md
> Source: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/nfuncs/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Quals 2025
**Difficulty:** 

## Description

Reversing (Flags 1 & 2) + Forensics (Flag 3)

## Concept

Reversing (Flags 1 & 2) + Forensics (Flag 3)

## Objective

Reproduce the documented solution for nfuncs and recover the flag.

## Prerequisites

- MinGW-w64 cross-compiler (sudo apt-get install mingw-w64 on Ubuntu/Debian)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Building
- Building (command 2)

## Tools

python, file

## Phases

### analysis: Building

Make sure you have enough cores! Ensure flag_1.png and flag_3.png also exist under src. Make src/resources/icon.ico large enough. The resulting executable will be named nfuncs.exe.

```bash
cd flag_video
python make_video.py
mv flag_2.mp4 ../src
```

### analysis: Building (command 2)

Make sure you have enough cores! Ensure flag_1.png and flag_3.png also exist under src. Make src/resources/icon.ico large enough. The resulting executable will be named nfuncs.exe.

```bash
cd src
make
```

## Source

- Repository: `Nautilus-Institute/quals-2025`
- Path: `nfuncs/README.md`
- Commit: `94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d`
- URL: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/nfuncs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
