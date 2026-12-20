# HITCON CTF 2014: puzzle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FC6161C64D81DAD`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/puzzle/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/puzzle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

Let’s start this challenge by taking a closer look to the image in a hex editor. There are a few things that should get your attention. There are two image headers: a JFIF and an EXIF header There are multiple JFXX thumbnails If we take the EXIF data from the image and put that in a new one we get the following image. So there must be something hidden in the first part of the image. Since there are multiple thumbnails and the title of the challenge is puzzle I figured we had to extract those thumbnails. A little bit research on JPEG headers was useful. This enabled me to write a script for extracting the thumbnails. This script extracts and creates 100 images. The second stage of the challen

## Concept

Let’s start this challenge by taking a closer look to the image in a hex editor. There are a few things that should get your attention. There are two image headers: a JFIF and an EXIF header There are multiple JFXX thumbnails If we take the EXIF data from the image and put that in a new one we get the following image. So there must be something hidden in the first part of the image. Since there are multiple thumbnails and the title of the challenge is puzzle I figured we had to extract those thumbnails. A little bit research on JPEG headers was useful. This enabled me to write a script for extracting the thumbnails. This script extracts and creates 100 images. The second stage of the challen

## Objective

Reproduce the documented solution for HITCON CTF 2014: puzzle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

Let’s start this challenge by taking a closer look to the image in a hex editor. There are a few things that should get your attention. There are two image headers: a JFIF and an EXIF header There are multiple JFXX thumbnails If we take the EXIF data from the image and put that in a new one we get the following image. So there must be something hidden in the first part of the image. Since there are multiple thumbnails and the title of the challenge is puzzle I figured we had to extract those thu

```py
# put all the images in the new image
def solve_im(new_im, arr):
    for i in range(100):
        name = str(i+1) + ".jpg"
        im = Image.open(name)
        new_im.paste(im, ((arr.index(i)%10)*128,arr.index(i)/10*96))
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/puzzle/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/puzzle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
