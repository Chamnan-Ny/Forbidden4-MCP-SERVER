# extract red chunk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-024A24B29480D0A1`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge5_whispers_in_the_medina/solution_files/extract_red_chunk.py
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge5_whispers_in_the_medina/solution_files/extract_red_chunk.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Extract the multi-layer LSB chunk from Red channel planes 0,1,2.
The payload is length-prefixed (32-bit big-endian) then UTF-8 text.

Usage:
  python3 extract_red_chunk.py --input ../media_files/whispers_in_the_medina.png

## Concept

Extract the multi-layer LSB chunk from Red channel planes 0,1,2.
The payload is length-prefixed (32-bit big-endian) then UTF-8 text.

Usage:
  python3 extract_red_chunk.py --input ../media_files/whispers_in_the_medina.png

## Objective

Use the documented extract red chunk script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- extract red chunk
- forensics
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Extract the multi-layer LSB chunk from Red channel planes 0,1,2.
The payload is length-prefixed (32-bit big-endian) then UTF-8 text.

Usage:
  python3 extract_red_chunk.py --input ../media_files/whispers_in_the_medina.png

**Expected:** The script's inputs and assumptions match the target.

### exploitation: extract red chunk

Run the documented extract red chunk script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
Extract the multi-layer LSB chunk from Red channel planes 0,1,2.
The payload is length-prefixed (32-bit big-endian) then UTF-8 text.

Usage:
  python3 extract_red_chunk.py --input ../media_files/whispers_in_the_medina.png
"""

import argparse
from pathlib import Path
from PIL import Image

def extract_bits_from_red(img_path: Path, planes=(0, 1, 2)):
    img = Image.open(img_path).convert('RGB')
    r, g, b = img.split()
    rp = r.load()
    w, h = img.size
    bits = []
    for plane in planes:
        mask = 1 << plane
        for y in range(h):
            for x in range(w):
                bits.append(1 if (rp[x, y] & mask) else 0)
    return bits

def bits_to_bytes(bits):
    out = bytearray()
    for i in range(0, len(bits), 8):
        byte = 0
        for b in bits[i:i+8]:
            byte = (byte << 1) | b
        out.append(byte)
    return bytes(out)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', default=str(Path(__file__).resolve().parent.parent / 'media_files' / 'whispers_in_the_medina.png'))
    args = parser.parse_args()

    img_path = Path(args.input)
    bits = extract_bits_from_red(img_path)
    raw = bits_to_bytes(bits)
    if len(raw) < 4:
        print('[-] Not enough data')
        return
    L = int.from_bytes(raw[:4], 'big')
    chunk_bytes = raw[4:4+L]
    try:
        chunk = chunk_bytes.decode('utf-8')
    except Exception as e:
        print('[-] Decode error:', e)
        return
    print('[+] Extracted chunk:')
    print(chunk)

if __name__ == '__main__':
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge5_whispers_in_the_medina/solution_files/extract_red_chunk.py`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge5_whispers_in_the_medina/solution_files/extract_red_chunk.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
