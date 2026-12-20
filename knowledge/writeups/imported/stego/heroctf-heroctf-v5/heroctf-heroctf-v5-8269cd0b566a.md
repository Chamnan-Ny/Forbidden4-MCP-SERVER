# LSD#2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD41C95FACAF9A35`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Steganography/LSD#2/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/LSD#2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Don't try to throw random tools at this poor image. Go back to the basics and learn the detection techniques. A little hint to make your life easier : 200x200 Good luck! Format : Hero{} Author : Thibz

## Concept

Don't try to throw random tools at this poor image. Go back to the basics and learn the detection techniques. A little hint to make your life easier : 200x200 Good luck! Format : Hero{} Author : Thibz

## Objective

Reproduce the documented solution for LSD#2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

python, file

## Phases

### analysis: Write up

In order to solve this challenge, it is enough to look at the title to give us an interesting lead: the LSD (Least-Significant Bit). The description tells us that it is useless to launch automatic scripts and that we have to think about it, too bad. There is a fairly simple way to detect traces of LSB in an image. Some basics before going further. A colour image is made up of pixels. Each pixel is composed of three RGB layers for Red Green Blue. In computing, each of the three layers is a value

```python
def stringToFile(string, dst):
    file = open(dst, 'w')
    file.write(string)
    file.close()

def binaryToString(binary):
    return ''.join([chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8)])

def decode(src):
    print("[-] Decoding... ")
    
    extracted_bin = ""
    img = Image.open(src, 'r')

    width, height = img.size
    print("[-] Image size: {}x{}".format(width, height))
    for x in range(0, 200):
        for y in range(0, 200):
            pixel = list(img.getpixel((x, y)))
            # Pixel[1] is the green plane
            extracted_bin = extracted_bin + str((pixel[1] & 1))
    
    stringToFile(binaryToString(extracted_bin), "extracted.txt")
    print("[-] Message extracted !")
    print("[-] Message saved as extracted.txt")
```

**Expected:** R : (11111111)
G : (00000000)
B : (00000000)

### analysis: Write up

This challenge is similar to last year's, but a little tougher. In order to solve this challenge, it is enough to look at the title to give us an interesting lead: the LSD (Least-Significant Bit). The description tells us that it is useless to launch automatic scripts and that we have to think about it, too bad. There is a fairly simple way to detect traces of LSB in an image. Some basics before going further. A colour image is made up of pixels. Each pixel is composed of three RGB layers for Re

```python
def stringToFile(string, dst):
    file = open(dst, 'w')
    file.write(string)
    file.close()

def binaryToString(binary):
    return ''.join([chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8)])

def decode(src):
    print("[-] Decoding... ")
    
    extracted_bin = ""
    img = Image.open(src, 'r')

    width, height = img.size
    print("[-] Image size: {}x{}".format(width, height))
    for x in range(0, 1500): # The diagonale has 1500 pixels
        pixel = list(img.getpixel((x, x)))
        # Pixel[2] is the blue plane
        extracted_bin = extracted_bin + str((pixel[2] & 1))
    
    stringToFile(binaryToString(extracted_bin), "extracted.txt")
    print("[-] Message extracted !")
    print("[-] Message saved as extracted.txt")
```

**Expected:** R : (11111111)
G : (00000000)
B : (00000000)

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Steganography/LSD#2/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/LSD#2/README.md
- Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Steganography/LSD#3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
