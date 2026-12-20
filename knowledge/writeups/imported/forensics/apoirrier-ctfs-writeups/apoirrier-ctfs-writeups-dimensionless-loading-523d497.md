# Dimensionless Loading

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A984989975D562A1`
> Repository: apoirrier/CTFs-writeups
> Original path: AwesomeCTF2020/Forensics/Dimensionless.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Forensics/Dimensionless.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** AwesomeCTF 2020
**Difficulty:** 

## Description

file flag.png returns the following: It's a PNG image all right, but here the size is 0x0. Using a hex editor, I confirm this looks like a PNG image with size 0x0. Let's recall from the PNG specification how the size of the image is determined. The image size is determined in the IHDR chunk, using 4 bytes for the width and 4 bytes for the height. Moreover, each chunk is validated using a CRC checksum.

## Concept

Reproduce the documented solution for Dimensionless Loading and recover the flag.

## Objective

Reproduce the documented solution for Dimensionless Loading and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

My solution is to bruteforce the size until I get the checksum that is present in the original image. The image size (in bytes) gives a rough estimate on the upper bound on the image dimensions. The following Python code performs this bruteforce: This gives the flag: Flag:

```python
import binascii

def compute_crc(w, h):
    hexw = "{:08x}".format(w)
    hexh = "{:08x}".format(h)
    return hex(binascii.crc32(bytes.fromhex("49484452{}{}0806000000".format(hexw, hexh))))

for w in range(2000):
    for h in range(2000):
        crc = compute_crc(w,h)
        if crc == "0x5b8af030":
            print(hex(w),hex(h))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AwesomeCTF2020/Forensics/Dimensionless.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Forensics/Dimensionless.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
