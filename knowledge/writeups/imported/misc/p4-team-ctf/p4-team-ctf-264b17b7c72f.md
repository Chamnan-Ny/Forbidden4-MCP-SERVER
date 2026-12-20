# stegano television

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF67EEA9DEA284B7`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/stegano_television/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/stegano_television/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

tl;dr Frames 231 and 463 contain parts of the flag We're given a gif file, with what looks like static noise. Let's start by splitting it to png of each frame using imagemagick: convert television.gif out.png That gave us 463 frames, our first guess was to read the noise as binary and search for the flag in all files but that didn't work out. While implementing the previous idea, we've noticed that some pixels are not entirely white or black, a quick script told us that this happens only in 2 images. (231 and 463) After taking a look at them we've noticed some interesting-looking arrangements: Multiplying pixels of those 2 frames gave us an image, from which we could barely read the flag ;)

## Concept

tl;dr Frames 231 and 463 contain parts of the flag We're given a gif file, with what looks like static noise. Let's start by splitting it to png of each frame using imagemagick: convert television.gif out.png That gave us 463 frames, our first guess was to read the noise as binary and search for the flag in all files but that didn't work out. While implementing the previous idea, we've noticed that some pixels are not entirely white or black, a quick script told us that this happens only in 2 images. (231 and 463) After taking a look at them we've noticed some interesting-looking arrangements: Multiplying pixels of those 2 frames gave us an image, from which we could barely read the flag ;)

## Objective

Reproduce the documented solution for stegano television and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author @apsdehal's solution
- Author @apsdehal's solution (command 2)

## Tools

python, file

## Phases

### exploitation: Author @apsdehal's solution

Since this was not the expected solution by the author, many people got image with barely readable flag. According to author: Every image i has to be xored i+1 and resulting image should be xored with image i+2 and so on. This would result in copies of original images which are xored. Following script can work fine: Extract pngs in pngs folder and This should result in clearly readable flag in image 231_comb.png and not yet written in 463.png. Xoring these two images lead to unreadable flag beca

```bash
cp pngs/0.png pngs/0_comb.png
```

### exploitation: Author @apsdehal's solution (command 2)

Since this was not the expected solution by the author, many people got image with barely readable flag. According to author: Every image i has to be xored i+1 and resulting image should be xored with image i+2 and so on. This would result in copies of original images which are xored. Following script can work fine: Extract pngs in pngs folder and This should result in clearly readable flag in image 231_comb.png and not yet written in 463.png. Xoring these two images lead to unreadable flag beca

```python
import os
for i in range(0, 463):
	s = 'convert pngs/%d_comb.png pngs/%d.png -fx "(((255*u)&(255*(1-v)))|((255*(1-u))&(255*v)))/255" pngs/%d_comb.png' % (i, i+1, i+1);
	os.system(s)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/stegano_television/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/stegano_television/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
