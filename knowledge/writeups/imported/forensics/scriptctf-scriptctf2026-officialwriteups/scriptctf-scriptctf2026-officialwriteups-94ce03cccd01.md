# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D9C18B95CA2EC1D`
> Repository: scriptCTF/scriptCTF2026-OfficialWriteups
> Original path: Forensics/John Cena/solve/solve.py
> Source: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Forensics/John%20Cena/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

secret_bits = ''.join(format(ord(char), '08b') for char in flag)

## Concept

secret_bits = ''.join(format(ord(char), '08b') for char in flag)

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- forensics

## Tools

john

## Phases

### analysis: Review the documented script

secret_bits = ''.join(format(ord(char), '08b') for char in flag)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from PIL import Image

flag = ''
# secret_bits = ''.join(format(ord(char), '08b') for char in flag)
img = Image.open('../src/john-cena.png')
pixels = img.load()
enc = Image.open('../attachments/enc.png')
enc_pixels = enc.load()
dec = ''
width, height = img.size
counter = 0
for i in range(1):
    for j in range(width):
        if pixels[i,j] != enc_pixels[i,j]:
            dec += '1'
        else:
            dec += '0'

chunks = [dec[i:i+8] for i in range(0, len(dec), 8)]
for i in chunks:
    flag += chr(int(i,2))

print(flag)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `scriptCTF/scriptCTF2026-OfficialWriteups`
- Path: `Forensics/John Cena/solve/solve.py`
- Commit: `1116819e74a78912a74a73a4dbbcfcf89be4ce05`
- URL: https://github.com/scriptCTF/scriptCTF2026-OfficialWriteups/blob/1116819e74a78912a74a73a4dbbcfcf89be4ce05/Forensics/John%20Cena/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
