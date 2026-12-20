# Acrophobia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B0F55652FE532D1`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/acrophobia/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/acrophobia/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

I have a~~n extreme or ir~~rational fear of heights, even when I'm not particularly high up. It seems like every other day someone is ~~helping~~ pushing me in hopes that I would fall from a window. That's why I dislike being exposed to heights, including in images. I'll crop all heights out of my sight.

## Concept

I have a~~n extreme or ir~~rational fear of heights, even when I'm not particularly high up. It seems like every other day someone is ~~helping~~ pushing me in hopes that I would fall from a window. That's why I dislike being exposed to heights, including in images. I'll crop all heights out of my sight.

## Objective

Reproduce the documented solution for Acrophobia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, exiftool

## Phases

### exploitation: Solution

1. Based on the challenge name, it can be inferred that the image is related to the aCropalypse vulnerability. 2. A Google search for the image's filename photo-1524821065909-083ad70f4743 would lead to the original photo hosted on Unsplash and the direct image link. The aspect ratio suggests that the original photo had a height of 4039px and width of 2268px. 3. Using exiftool would show that there is trailer data after the IEND chunk. In addition, the colour type of the image is RGBA, suggesting

Documented artifact:
Found 12855829 trailing bytes!
Extracted 12846389 bytes of idat!
building bitstream...
reconstructing bit-shifted bytestreams...
Scanning for viable parses...
Found viable parse at bit offset 72666!
Generating output PNG...
Fixing filters...
Done!

**Expected:** show that there is trailer data after the IEND chunk.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/acrophobia/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/acrophobia/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
