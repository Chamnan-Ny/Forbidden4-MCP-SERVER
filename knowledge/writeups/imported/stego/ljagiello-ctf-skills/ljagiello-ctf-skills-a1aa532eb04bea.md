# CTF Forensics - Image Steganography - AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-783DAFBFA459A3FC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#avi-frame-differential-pixel-steganography-h4ckit-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `video_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Compare consecutive video frames pixel-by-pixel. Pixels that increment by exactly 1 encode a "1" bit; unchanged pixels encode "0". Collect bits to form a Brainfuck program or binary message.

## Concept

Apply the documented AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Compare consecutive video frames pixel-by-pixel. Pixels that increment by exactly 1 encode a "1" bit; unchanged pixels encode "0". Collect bits to form a Brainfuck program or binar
- AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016)

## Tools

python, binwalk

## Phases

### analysis: Recognize AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016)

Compare consecutive video frames pixel-by-pixel. Pixels that increment by exactly 1 encode a "1" bit; unchanged pixels encode "0". Collect bits to form a Brainfuck program or binary message.

### exploitation: AVI Frame Differential Pixel Steganography (H4ckIT CTF 2016)

Apply the documented avi frame differential pixel steganography (h4ckit ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import subprocess

def extract_frame_differential(frame_dir, num_frames):
    """Compare consecutive frames: incremented pixel = 1, same = 0"""
    bits = ""

    for i in range(num_frames - 1):
        img1 = Image.open(f"{frame_dir}/.png")
        img2 = Image.open(f"{frame_dir}/.png")

        pixels1 = list(img1.getdata())
        pixels2 = list(img2.getdata())

        for p1, p2 in zip(pixels1, pixels2):
            if p1 != p2:
                # Pixel changed (incremented by 1) = bit "1"
                bits += "1"
            else:
                bits += "0"

    # Convert bits to ASCII or interpret as Brainfuck
    message = ""
    for i in range(0, len(bits), 8):
        byte = int(bits[i:i+8], 2)
        if 32 <= byte < 127:
            message += chr(byte)

    return message

# Extract frames from AVI first:
# binwalk video.avi  (extracts embedded PNG/BMP frames)
# or: ffmpeg -i video.avi frame_%04d.png
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#avi-frame-differential-pixel-steganography-h4ckit-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
