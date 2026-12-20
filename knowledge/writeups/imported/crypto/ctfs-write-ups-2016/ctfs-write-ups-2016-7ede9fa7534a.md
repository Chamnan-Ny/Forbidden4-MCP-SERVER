# Cyber Security Challenge 2016: Where's Waldo?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-236BEF0D89E84535`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Cryptography/Wheres-waldo/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/Wheres-waldo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Cryptography Points: 40 Challenge designer: Cédric Bassem Description: Waldo has really outdone himself this time! Can you find him? Hints: Waldo is well hidden within the image

## Concept

Category: Cryptography Points: 40 Challenge designer: Cédric Bassem Description: Waldo has really outdone himself this time! Can you find him? Hints: Waldo is well hidden within the image

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Where's Waldo? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file

## Phases

### analysis: Write-up

Waldo is hidden within the above image by using an image steganography technique called LSB steganography. With least significant bits steganography (LSB), data is hidden within an image by altering the least significant bit of each byte. For a BMP file using a 24 bit color representation, each color is represented by three bytes, one for every base color in RGB. Changes in the LSB of every byte have minimal impact on the color and are indiscernible to the human eye. One way of detecting LSB ste

```python
from PIL import Image  
  
im = Image.open("encoded.bmp")  
pix = im.load()  
width, height = im.size  
  
extracted_bits = []  
for y in range(height):  
    for x in range(width):  
	        r, g, b = pix[(x,y)]  
	        extracted_bits.append(r & 1)  
	        extracted_bits.append(g & 1)  
	        extracted_bits.append(b & 1)  
	  
	extracted_byte_bits = [extracted_bits[i:i+8] for i in range(0, len(extracted_bits), 8)]  
	with open("secret.bmp", "wb") as out:  
	    for byte_bits in extracted_byte_bits:  
	                byte_str = ''.join(str(x) for x in byte_bits)  
	        byte = chr(int(byte_str, 2))  
	        out.write(byte)
```

**Expected:** shows an LSB enhancement of the above image.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Cryptography/Wheres-waldo/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Cryptography/Wheres-waldo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
