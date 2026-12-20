# Unimportant

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-566B865FC65E71E4`
> Repository: apoirrier/CTFs-writeups
> Original path: TJCTF2020/Forensics/Unimportant.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Forensics/Unimportant.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** TJCTF 2020
**Difficulty:** 

## Description

Well as the source is given, this challenge looks more like a reversing challenge than a forensics one. We get a source image and a flag, and the flag is encoded into the image. We just need to reverse it.

## Concept

Reproduce the documented solution for Unimportant and recover the flag.

## Objective

Reproduce the documented solution for Unimportant and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

python

## Phases

### exploitation: Solution

Each bit of the flag is encoded in the pixel 1 of the image with the following formula: Meaning it is encoded in the second least significant bit. I'm just reusing their code to get the flag. Flag:

```python
encoded[i] = pixel[i][1]&~0b10|(bits[i]<<1)
```

### exploitation: Solution (command 2)

Each bit of the flag is encoded in the pixel 1 of the image with the following formula: Meaning it is encoded in the second least significant bit. I'm just reusing their code to get the flag. Flag:

```python
from PIL import Image

def decode(img, size):
	pixels = img.load()
	bits = []
	i = 0
	for x in range(img.width):
		for y in range(img.height):
			pixel = pixels[x,y]
			bits.append((pixel[1]&0b10)>>1)
			i += 1
			if i == size:
				return bits

img = Image.open("unimportant.png")
# Bruteforce the offset
for offset in range(0, 4):
	bits = decode(img, 400+offset)
	bits_str = "".join(str(c) for c in bits)
	bits_int = int(bits_str, 2)
	bits_hex = hex(bits_int)
	if bits_hex[2:4] == "74": # This is a t
		print(bytes.fromhex(bits_hex[2:2*(len(bits_hex)//2)]))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TJCTF2020/Forensics/Unimportant.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Forensics/Unimportant.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
