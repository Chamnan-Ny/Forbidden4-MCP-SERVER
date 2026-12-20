# CTF Forensics - Image Steganography - GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33BA145516250C4B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#gif-frame-plte-chunk-concatenation-to-elf-icectf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A GIF hides a Linux ELF binary by breaking it into indexed PNG frames. Each frame's PLTE (palette) chunk holds the next slice of the binary — the actual pixel data is irrelevant. Extract with Pillow: iterate frames, convert each to PNG, walk the PNG chunks, concatenate every PLTE body, and the result is a valid ELF file.

## Concept

Apply the documented GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- A GIF hides a Linux ELF binary by breaking it into indexed PNG frames. Each frame's PLTE (palette) chunk holds the next slice of the binary — the actual pixel data is irrelevant. E
- GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018)

## Tools

python, file

## Phases

### analysis: Recognize GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018)

A GIF hides a Linux ELF binary by breaking it into indexed PNG frames. Each frame's PLTE (palette) chunk holds the next slice of the binary — the actual pixel data is irrelevant. Extract with Pillow: iterate frames, convert each to PNG, walk the PNG chunks, concatenate every PLTE body, and the result is a valid ELF file.

### exploitation: GIF Frame PLTE Chunk Concatenation to ELF (IceCTF 2018)

Apply the documented gif frame plte chunk concatenation to elf (icectf 2018) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image, ImagePalette
import struct

def read_png_plte(png_bytes):
    i = 8  # skip PNG magic
    while i I", png_bytes[i:i+4])[0]
        ctype  = png_bytes[i+4:i+8]
        body   = png_bytes[i+8:i+8+length]
        if ctype == b"PLTE":
            return body
        i += 12 + length
    return b""

payload = bytearray()
with Image.open("carrier.gif") as gif:
    for frame in range(gif.n_frames):
        gif.seek(frame)
        png_buf = io.BytesIO()
        gif.save(png_buf, "PNG")
        payload += read_png_plte(png_buf.getvalue())

open("recovered.elf", "wb").write(payload)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#gif-frame-plte-chunk-concatenation-to-elf-icectf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
