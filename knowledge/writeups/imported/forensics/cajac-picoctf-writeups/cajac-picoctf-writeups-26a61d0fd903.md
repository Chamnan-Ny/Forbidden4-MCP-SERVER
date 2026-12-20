# RED

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BBAD2E992AE0037`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2025/Forensics/RED.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/Forensics/RED.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/460

## Concept

Challenge link: https://learn.cylabacademy.org/library/460

## Objective

Reproduce the documented solution for RED and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Check for exif data
- Check for exif data (command 2)
- Write a extraction script

## Tools

python, file, exiftool, zsteg

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/460

**Expected:** Level: Easy
Points: 100
Tags: Forensics, picoCTF 2025, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Shuailin Pan (LeConjuror)

Description:
RED, RED, RED, RED
Download the image: red.png

Hints:
1. The picture seems pure, but is it though?
2. Red?Ged?Bed?Aed?
3. Check whatever Facebook is called now.

### analysis: Check for exif data

Next, we check for exif data with exiftool The Poem information looks weird! Let's look closer on each line of it like this Here we note that the first letter on each line becomes CHECKLSB or more clearly Check LSB. LSB as in Least Significant Bit.

```bash
┌──(Pillow)─(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ exiftool red.png
ExifTool Version Number         : 13.10
File Name                       : red.png
Directory                       : .
File Size                       : 796 bytes
File Modification Date/Time     : 2025:04:12 17:39:36+02:00
File Access Date/Time           : 2025:04:12 17:40:04+02:00
File Inode Change Date/Time     : 2025:04:12 17:39:36+02:00
File Permissions                : -rwxrwxrwx
File Type                       : PNG
File Type Extension             : png
MIME Type                       : image/png
Image Width                     : 128
Image Height                    : 128
Bit Depth                       : 8
Color Type                      : RGB with Alpha
Compression                     : Deflate/Inflate
Filter                          : Adaptive
Interlace                       : Noninterlaced
Poem                            : Crimson heart, vibrant and bold,.Hearts flutter at your sight..Evenings glow softly red,.Cherries burst with sweet life..Kisses linger with your warmth..Love deep as merlot..Scarlet leaves falling softly,.Bold in every stroke.
Image Size                      : 128x128
Megapixels                      : 0.016
```

### analysis: Check for exif data (command 2)

Next, we check for exif data with exiftool The Poem information looks weird! Let's look closer on each line of it like this Here we note that the first letter on each line becomes CHECKLSB or more clearly Check LSB. LSB as in Least Significant Bit.

```bash
┌──(Pillow)─(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ exiftool -T -Poem red.png | tr '.' '\n'
Crimson heart, vibrant and bold,
Hearts flutter at your sight

Evenings glow softly red,
Cherries burst with sweet life

Kisses linger with your warmth

Love deep as merlot

Scarlet leaves falling softly,
Bold in every stroke
```

### exfiltration: Write a extraction script

Next, we write a small extraction script in Python and Pillow It took some trial-and-error to figure out that: The encoded information is the same on each row of the image, so only one row needs to be read The flag is Base64-encoded

```python
#!/usr/bin/env python

from PIL import Image
from base64 import b64decode

image = Image.open("red.png")
image = image.convert("RGBA")

width, height = image.size

# Read the LSB-bit of each channel in the image for the first row only
bin_array = []
for y in range(1):
    for x in range(width):
        channel = image.getpixel((x, y))
        bin_array.append(str(channel[0] & 1))  # Red
        bin_array.append(str(channel[1] & 1))  # Green
        bin_array.append(str(channel[2] & 1))  # Blue
        bin_array.append(str(channel[3] & 1))  # Alpha

bin_string = "".join(bin_array)

# Divide the binary string into an array of 8-bit binary string chunks
n = 8
split_array = [bin_string[i:i+n] for i in range(0, len(bin_string), n)]

# Convert to ascii text and base64-decode
flag = ""
for item in split_array:
    flag += chr(int(item, 2))
print(b64decode(flag).decode())
```

### flag_recovery: Get the flag

Finally, we run the script to get the flag

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ source ~/Python_venvs/Pillow/bin/activate

┌──(Pillow)─(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ ./get_flag.py
<REDACTED_FLAG>
```

### analysis: Search with all methods

Alternatively, we can use zsteg to search with all methods. Install it with sudo gem install zsteg if needed. We note the long and repeating string that looks base64-encoded in the beginning of the rather long output. Next, we try to extract only the first part

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ zsteg -a red.png

meta Poem           .. text: "Crimson heart, vibrant and bold,\nHearts flutter at your sight.\nEvenings glow softly red,\nCherries burst with sweet life.\nKisses linger with your warmth.\nLove deep as merlot.\nScarlet leaves falling softly,\nBold in every stroke."
b1,rgba,lsb,xy      .. text: "cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ=="
b1,rgba,msb,xy      .. file: OpenPGP Public Key
b2,g,lsb,xy         .. text: "ET@UETPETUUT@TUUTD@PDUDDDPE"
b2,rgb,lsb,xy       .. file: OpenPGP Secret Key
b2,bgr,msb,xy       .. file: OpenPGP Public Key
b2,rgba,lsb,xy      .. file: OpenPGP Secret Key
b2,rgba,msb,xy      .. text: "CIkiiiII"
```

**Expected:** output.

### analysis: Search with all methods (command 2)

Alternatively, we can use zsteg to search with all methods. Install it with sudo gem install zsteg if needed. We note the long and repeating string that looks base64-encoded in the beginning of the rather long output. Next, we try to extract only the first part

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ zsteg -E '1b,rgba,lsb' red.png | cut -c1-68
cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==cGlj

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ zsteg -E '1b,rgba,lsb' red.png | cut -c1-64
cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==
```

**Expected:** output.

### flag_recovery: Get the flag again

Finally, we base64-decode the string and get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2025/Forensics/RED]
└─$ zsteg -E '1b,rgba,lsb' red.png | cut -c1-64 | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2025/Forensics/RED.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2025/Forensics/RED.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
