# SECCON CTF 2014: SECCON Wars: The Flag Awakens

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E71D8504BFF15C88`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/seccon-wars-the-flag-awakens/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/seccon-wars-the-flag-awakens/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

The challenge links to a YouTube video: . A bunch of Japanese text is displayed, but the description of the challenge told us that we weren’t required to understand it. At 56 seconds from the start of the video, the SECCON logo stands in front of the text, and we can see a QR code sliding in the background. So, I recorded the frames of the video using VLC. To do so, you have to click on _Tools_ → _Preferences_, set the settings to _All_ and in the section _Video_, click _Filters_ and enable _Scene video filter_. Then under the _Filters_ menu click _scene filter_ to configure it. I configured it to save every frame, and started to play the video at the begining of the appearance of the QR cod

## Concept

The challenge links to a YouTube video: . A bunch of Japanese text is displayed, but the description of the challenge told us that we weren’t required to understand it. At 56 seconds from the start of the video, the SECCON logo stands in front of the text, and we can see a QR code sliding in the background. So, I recorded the frames of the video using VLC. To do so, you have to click on _Tools_ → _Preferences_, set the settings to _All_ and in the section _Video_, click _Filters_ and enable _Scene video filter_. Then under the _Filters_ menu click _scene filter_ to configure it. I configured it to save every frame, and started to play the video at the begining of the appearance of the QR cod

## Objective

Reproduce the documented solution for SECCON CTF 2014: SECCON Wars: The Flag Awakens and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

The challenge links to a YouTube video: . A bunch of Japanese text is displayed, but the description of the challenge told us that we weren’t required to understand it. At 56 seconds from the start of the video, the SECCON logo stands in front of the text, and we can see a QR code sliding in the background. So, I recorded the frames of the video using VLC. To do so, you have to click on _Tools_ → _Preferences_, set the settings to _All_ and in the section _Video_, click _Filters_ and enable _Sce

```python
import subprocess
from PIL import Image

width = 400
height = 300
result = Image.new('RGBA', (width, height))

img_list = subprocess.check_output(['ls', './']).split(b'\n')
i = 0
for img in img_list:
  if img[-4:] != b'.png':
    continue
  image = Image.open(img.decode('utf-8'))
  rgb_im = image.convert('RGB')
  for x in range(image.size[0]):
    for y in range(3):
      r, g, b = rgb_im.getpixel((x, image.size[1] - 1))
      result.putpixel((x, i + y),(r, g, b, 255))
    i += 3
result.save('result.png')
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/seccon-wars-the-flag-awakens/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/seccon-wars-the-flag-awakens/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
