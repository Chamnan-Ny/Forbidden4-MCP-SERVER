# LSD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08F892D0DBFC3293`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Steganography/LSD/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/LSD/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Don't try to throw random tools at this poor image. Go back to the basics and learn the detection techniques. Format : Hero{} Author : Thib

## Concept

Don't try to throw random tools at this poor image. Go back to the basics and learn the detection techniques. Format : Hero{} Author : Thib

## Objective

Reproduce the documented solution for LSD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python

## Phases

### analysis: Write up

Through this challenge, I wanted to force the players to understand how the LSB works rather than just throwing random bruteforce tools. 1. By playing a little with the contrast of the image, we realize that there is a diagonal line of pixels that is quite strange: it is a diagonal LSB! 2. Simply iterate over all the diagonal pixels of the image and concatenate the bits of the three RGB(A) channels

```python
def decode(src):
    print("[-] Decoding... ")
    
    extracted_bin = ""
    img = Image.open(src, 'r')
    if img.mode == 'RGB':
        mode = 3
        print("[-] RGB mode")
    elif img.mode == 'RGBA':
        mode = 4
        print("[-] RGBA mode")
    width, height = img.size
    print("[-] Image size: {}x{}".format(width, height))
    for i in range(0, width):
        pixel = list(img.getpixel((i, i)))
        for n in range(0,mode):
            extracted_bin = extracted_bin + str((pixel[n]&1))
    print("[-] Message extracted in binary: {}".format(extracted_bin))
    print("[-] Message extracted in string: " + binaryToString(extracted_bin))

def stringToBinary(string):
    return ''.join([format(ord(i), "08b") for i in string])
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Steganography/LSD/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/LSD/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
