# Static Scripting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD4EF9F64F7F9598`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Static_Scripting.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Static_Scripting.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Who doesn't like to watch some static noise? Hint: The video duration is not random A video was attached.

## Concept

Who doesn't like to watch some static noise? Hint: The video duration is not random A video was attached.

## Objective

Reproduce the documented solution for Static Scripting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

Attached was a video of 24:00 minutes where each frame looked like a collection of random colorful pixels such as: The hint said that the video duration isn't random. Let's try to collect more information about the video: Output: So all 14400 frames are unique. Also, in what seems to be a too-odd-to-be-true coincidence (especially given the hint), video dimensions are 160x90, which adds up to 14400 as well. So, perhaps each frame gives us some kind of information needed in order to create an add

```python
import numpy
import hashlib
import cv2

frames = set()

vidcap = cv2.VideoCapture('static.avi')
success, image = vidcap.read()

while success:
    frame = image.view(numpy.uint8)
    frame_hash = hashlib.md5(frame).hexdigest()
    frames.add(frame_hash)
    success, image = vidcap.read()

print("Number of frames:        {}".format(int(vidcap.get(cv2.CAP_PROP_FRAME_COUNT))))
print("Number of unique frames: {}".format(len(frames)))
print("Video width:             {}".format(int(vidcap.get(cv2.CAP_PROP_FRAME_WIDTH))))
print("Video height:            {}".format(int(vidcap.get(cv2.CAP_PROP_FRAME_HEIGHT))))
```

**Expected:** Output: So all 14400 frames are unique.

### exploitation: Solution (command 2)

Attached was a video of 24:00 minutes where each frame looked like a collection of random colorful pixels such as: The hint said that the video duration isn't random. Let's try to collect more information about the video: Output: So all 14400 frames are unique. Also, in what seems to be a too-odd-to-be-true coincidence (especially given the hint), video dimensions are 160x90, which adds up to 14400 as well. So, perhaps each frame gives us some kind of information needed in order to create an add

```bash
root@kali:/media/sf_CTFs/technion/Static_Scripting/static# python3 info.py
Number of frames:        14400
Number of unique frames: 14400
Video width:             160
Video height:            90
```

**Expected:** Output: So all 14400 frames are unique.

### exploitation: Solution (command 3)

Attached was a video of 24:00 minutes where each frame looked like a collection of random colorful pixels such as: The hint said that the video duration isn't random. Let's try to collect more information about the video: Output: So all 14400 frames are unique. Also, in what seems to be a too-odd-to-be-true coincidence (especially given the hint), video dimensions are 160x90, which adds up to 14400 as well. So, perhaps each frame gives us some kind of information needed in order to create an add

```python
from PIL import Image
import numpy
import hashlib
import cv2

def bgr2rgb(bgr):
    return tuple(bgr)[::-1]

def main():
    vidcap = cv2.VideoCapture('static.avi')

    frame_count = int(vidcap.get(cv2.CAP_PROP_FRAME_COUNT))
    width       = int(vidcap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height      = int(vidcap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    assert(width * height == frame_count)

    img = Image.new('RGB', (width, height))
    img_pixels = img.load()

    for h in range(height):
        for w in range(width):
            success, frame = vidcap.read()
            assert(success)

            # Translate from cv2 format (BRG) to PIL format (RGB)
            img_pixels[w, h] = bgr2rgb(frame[h, w])

    img.save("out.png")

    success, _ = vidcap.read()
    assert(success == False)

if __name__ == "__main__":
    main()
```

**Expected:** Output: So all 14400 frames are unique.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Static_Scripting.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Static_Scripting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
