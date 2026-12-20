# DEADFACE CTF: Sneaky Static Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28EE511D76F2D1D3`
> Repository: url/blog-cyberhacktics-org-089fe3c16f
> Original path: https://blog.cyberhacktics.org/deadface-ctf-sneaky-static-walkthrough/
> Source: https://blog.cyberhacktics.org/deadface-ctf-sneaky-static-walkthrough/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Deadface CTF Sneaky Static Walkthrough.html
**Difficulty:** 

## Description

In the Sneaky Static challenge, players are given a video that contains two separate mp4 files and must figure out how to extract the hidden file. Players can download the video from the link in the challenge. When players play the video, it will show a 2-second clip: If players use exiftool, they’ll get their first indication that a second video is hidden in video.mp4. Looking at the metadata, players will see an *“Ingredients File Path”* showing video2.mp4. MP4 videos start with an ftyp atom - a type of structure in an MP4 file. An ftyp atom defines the file type and the common data structures used (https://openmp4file.com/format.html). Players can perform a string search using hexeditor for ftyp. They’ll see there are two ftyp atoms: one at 0x00000000 and another at 0x001A73F7. The hexadecimal offset value (0x001A73F7) can be converted to decimal (1733623) here: https://www.rapidtable

## Concept

In the Sneaky Static challenge, players are given a video that contains two separate mp4 files and must figure out how to extract the hidden file. Players can download the video from the link in the challenge. When players play the video, it will show a 2-second clip: If players use exiftool, they’ll get their first indication that a second video is hidden in video.mp4. Looking at the metadata, players will see an *“Ingredients File Path”* showing video2.mp4. MP4 videos start with an ftyp atom - a type of structure in an MP4 file. An ftyp atom defines the file type and the common data structures used (https://openmp4file.com/format.html). Players can perform a string search using hexeditor for ftyp. They’ll see there are two ftyp atoms: one at 0x00000000 and another at 0x001A73F7. The hexadecimal offset value (0x001A73F7) can be converted to decimal (1733623) here: https://www.rapidtable

## Objective

Reproduce the documented solution for DEADFACE CTF: Sneaky Static Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, exiftool

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
exiftool video.mp4
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** dd if=video.mp4 of=video_new.mp4 bs=1 skip=1733623

## Source

- Repository: `url/blog-cyberhacktics-org-089fe3c16f`
- Path: `https://blog.cyberhacktics.org/deadface-ctf-sneaky-static-walkthrough/`
- Commit: ``
- URL: https://blog.cyberhacktics.org/deadface-ctf-sneaky-static-walkthrough/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
