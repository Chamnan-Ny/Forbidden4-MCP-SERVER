# CTF Forensics - Advanced Steganography (Part 2) - MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88C7E277C2AB405A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#mjpeg-extra-bytes-after-ffd9-steganography-polictf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** CTF Skills
**Difficulty:** 

## Description

MJPEG video frames that contain extra bytes after the JPEG end-of-image marker (FFD9) hide data in the padding.

## Concept

Apply the documented MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- MJPEG video frames that contain extra bytes after the JPEG end-of-image marker (FFD9) hide data in the padding.
- MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017)

## Tools

python, file, binwalk

## Phases

### analysis: Recognize MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017)

MJPEG video frames that contain extra bytes after the JPEG end-of-image marker (FFD9) hide data in the padding.

### exploitation: MJPEG Extra Bytes After FFD9 Steganography (PoliCTF 2017)

Apply the documented mjpeg extra bytes after ffd9 steganography (polictf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Split MJPEG into individual frames
frames = open('video.mjpeg', 'rb').read().split(b'\xff\xd8')

hidden = b""
for frame in frames:
    if not frame: continue
    frame = b'\xff\xd8' + frame
    # Find JPEG EOI marker
    eoi = frame.find(b'\xff\xd9')
    if eoi != -1:
        extra = frame[eoi + 2:]  # bytes after FFD9
        if extra:
            hidden += extra

print(hidden.decode(errors='ignore'))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced-2.md#mjpeg-extra-bytes-after-ffd9-steganography-polictf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
