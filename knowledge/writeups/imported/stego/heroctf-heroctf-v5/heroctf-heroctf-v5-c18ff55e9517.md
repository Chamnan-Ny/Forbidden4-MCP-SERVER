# Subliminal#2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A6507C7F4A2EBF2`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Steganography/Subliminal#2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/Subliminal#2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

An image has been hidden in this video. Don't fall into madness. Little squares size : 20x20 pixels Format : Hero{} Author : Thibz

## Concept

An image has been hidden in this video. Don't fall into madness. Little squares size : 20x20 pixels Format : Hero{} Author : Thibz

## Objective

Reproduce the documented solution for Subliminal#2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, file

## Phases

### analysis: Write up

To really understand what is going on in this video, we have to watch it entirely. Around the middle of the video, we can see some squares with text part on it. The video is divided into frames and each frame contains a 20x20 pixels part of the flag image. To retrieve the flag, we have to invert the process.

```python
def retrieve_image(video_path, output_path):
    video = cv2.VideoCapture(video_path)
    width = int(video.get(3))
    height = int(video.get(4))

    # Black image at the beginning
    image = np.zeros((height, width, 3), np.uint8)

    i = 0
    while True:
        # Read a video frame
        ret, frame = video.read()
        if not ret:
            break

        # Get the square and add it to the flag file
        x = i % (width // 20) * 20
        y = i // (width // 20) * 20
        image[y:y+20, x:x+20] = frame[y:y+20, x:x+20]
        i += 1
    
    cv2.imwrite(output_path, image)
    video.release()
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Steganography/Subliminal#2/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/Subliminal#2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
