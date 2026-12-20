# 35-pentimento

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-086AAC255257FB8F`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/35-pentimento.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/35-pentimento.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

pentimento.gif — 1,195,851 B. GIF89a, 480x360, 11 frames, looping forever. Every frame is full-canvas, non-interlaced, and — critically — carries its own 256-entry local colour table. The global colour table is just a grey ramp for old viewers and is overridden by every frame. dish-notes.txt — the colourman's note: states the mechanism in trade language, and warns about the one thing that destroys it. description.txt — story only.

## Concept

pentimento.gif — 1,195,851 B. GIF89a, 480x360, 11 frames, looping forever. Every frame is full-canvas, non-interlaced, and — critically — carries its own 256-entry local colour table. The global colour table is just a grey ramp for old viewers and is overridden by every frame. dish-notes.txt — the colourman's note: states the mechanism in trade language, and warns about the one thing that destroys it. description.txt — story only.

## Objective

Reproduce the documented solution for 35-pentimento and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve

## Tools

python, strings, file, exiftool

## Phases

### exploitation: Solve

solve.py opens pentimento.gif and takes the stage-34 flag as its key, parsing the container byte by byte with its own GIF reader and LZW decoder — an image library only appears at the end, as an independent renderer cross-checked pixel-for-pixel against the hand parse. It prints the recovered flag and share, plus the frame-delay and comment decoys as found.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/35-pentimento.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/35-pentimento.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
