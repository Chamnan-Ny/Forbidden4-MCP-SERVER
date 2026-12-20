# WhiteHat Grand Prix Qualification Round 2015: Ca Mau

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C2622EA6A808E7B`
> Repository: ctfs/write-ups-2015
> Original path: whitehat-grand-prix-qualification-2015/forensics/ca-mau/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/forensics/ca-mau/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Whitehat Grand Prix Qualification 2015
**Difficulty:** 

## Description

by polym This write-up is based on following write-ups: Vietnamese We are given a video of several colored bouncing balls, viewable here. If you watch the video, you sometimes see frames that seem to contain something else than just bouncing balls. Therefore, we extract all individual frames to find these different frames: If you open files with size less than 20000 bytes, you see either black frames or frames with some ASCII art: We move these smaller frames into an individual folder frames/: Then, we only select those frames that show unique ASCII art and put them in a new tiff: Now, we put the ASCII art pieces together as overlapping layers to complete the puzzle using gimp: The frames sp

## Concept

by polym This write-up is based on following write-ups: Vietnamese We are given a video of several colored bouncing balls, viewable here. If you watch the video, you sometimes see frames that seem to contain something else than just bouncing balls. Therefore, we extract all individual frames to find these different frames: If you open files with size less than 20000 bytes, you see either black frames or frames with some ASCII art: We move these smaller frames into an individual folder frames/: Then, we only select those frames that show unique ASCII art and put them in a new tiff: Now, we put the ASCII art pieces together as overlapping layers to complete the puzzle using gimp: The frames sp

## Objective

Reproduce the documented solution for WhiteHat Grand Prix Qualification Round 2015: Ca Mau and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Phases

### analysis: Write-up

by polym This write-up is based on following write-ups: Vietnamese We are given a video of several colored bouncing balls, viewable here. If you watch the video, you sometimes see frames that seem to contain something else than just bouncing balls. Therefore, we extract all individual frames to find these different frames: If you open files with size less than 20000 bytes, you see either black frames or frames with some ASCII art: We move these smaller frames into an individual folder frames/: T

```bash
mkdir frames
find . -size -62k -exec mv {} frames/{} \;
cd frames/
```

**Expected:** $ ffmpeg -i for100.mp4 for100-%d.png
[...]
$ ls -lS 
[...]
-rw-r--r--   1 xxx  xxx     326773 Jan  3 11:30 for100-14407.png
-rw-r--r--   1 xxx  xxx     326323 Jan  3 11:30 for100-24023.png
[...]
-rw-r--r--   1 xxx  xxx      64310 Jan  3 11:31 for100-36974.png
-rw-r--r--   1 xxx  xxx      19474 Jan  3 11:59 for100-7136.png
[...]
-rw-r--r--   1 xxx  xxx       9623 Jan  3 11:59 for100-57618.png
-rw-r--r--   1 xxx  xxx       9308 Jan  3 11:59 for100-57617.png
[...]
-rw-r--r--   1 xxx  xxx       1083 Jan  3 11:29 for100-9675.png
-rw-r--r--   1 xxx  xxx       1076 Jan  3 11:30 for100-21559.png

### analysis: Write-up (command 2)

by polym This write-up is based on following write-ups: Vietnamese We are given a video of several colored bouncing balls, viewable here. If you watch the video, you sometimes see frames that seem to contain something else than just bouncing balls. Therefore, we extract all individual frames to find these different frames: If you open files with size less than 20000 bytes, you see either black frames or frames with some ASCII art: We move these smaller frames into an individual folder frames/: T

```bash
convert for100-21560.png for100-3078.png for100-40981.png for100-57614.png  for100-68106.png for100-7136.png stack.tiff
```

**Expected:** $ ffmpeg -i for100.mp4 for100-%d.png
[...]
$ ls -lS 
[...]
-rw-r--r--   1 xxx  xxx     326773 Jan  3 11:30 for100-14407.png
-rw-r--r--   1 xxx  xxx     326323 Jan  3 11:30 for100-24023.png
[...]
-rw-r--r--   1 xxx  xxx      64310 Jan  3 11:31 for100-36974.png
-rw-r--r--   1 xxx  xxx      19474 Jan  3 11:59 for100-7136.png
[...]
-rw-r--r--   1 xxx  xxx       9623 Jan  3 11:59 for100-57618.png
-rw-r--r--   1 xxx  xxx       9308 Jan  3 11:59 for100-57617.png
[...]
-rw-r--r--   1 xxx  xxx       1083 Jan  3 11:29 for100-9675.png
-rw-r--r--   1 xxx  xxx       1076 Jan  3 11:30 for100-21559.png

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `whitehat-grand-prix-qualification-2015/forensics/ca-mau/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/forensics/ca-mau/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
