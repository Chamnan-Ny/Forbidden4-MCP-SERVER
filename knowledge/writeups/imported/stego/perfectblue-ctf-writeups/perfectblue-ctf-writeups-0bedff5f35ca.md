# misc01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E88406C1198BF6C`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/misc01/writeup.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc01/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat GrandPrix 06 - Misc 2 ============================== Hoi An is colorful ancient town, right? http://{target_ip}/Trip_to_Hoi_An.png Hints The embedded data is encrypted using AES. Writeup First, we download the image. It is a beautiful image in Vietnam: We immediately notice that there is data appended to the end of the image, by searching for IEND: This means there is another png file appended to our image. We also see the comment in the first image, stating: Extracting the second png, we get this image: This is a weird QR code. After filtering it to black and white, we get: With the power of QR scanners like Snapchat, we are able to decode this, and it says: or 'The password for this picture is: RGB'. From here, we spent a day trying to find which stego tool was used to hide data, and we eventually found that the correct tool was "Stegosuite." Using the latest version of steg

## Concept

WhiteHat GrandPrix 06 - Misc 2 ============================== Hoi An is colorful ancient town, right? http://{target_ip}/Trip_to_Hoi_An.png Hints The embedded data is encrypted using AES. Writeup First, we download the image. It is a beautiful image in Vietnam: We immediately notice that there is data appended to the end of the image, by searching for IEND: This means there is another png file appended to our image. We also see the comment in the first image, stating: Extracting the second png, we get this image: This is a weird QR code. After filtering it to black and white, we get: With the power of QR scanners like Snapchat, we are able to decode this, and it says: or 'The password for this picture is: RGB'. From here, we spent a day trying to find which stego tool was used to hide data, and we eventually found that the correct tool was "Stegosuite." Using the latest version of steg

## Objective

Reproduce the documented solution for misc01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
Find the password to get the colors using stego tool
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
VGhlIHBhc3N3b3JkIGZvciB0aGlzIHBpY3R1cmUgaXM6IFJHQg==

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
root@4aa2f718fd26:/# stegosuite -x -d  -k RGB Trip_to_Hoi_An.png    
Loading png image from /Trip_to_Hoi_An.png
07:55:30.405 @ main (PNGImage.java:27) Width, height, type: 1440*810*5
Extracting data...
07:55:30.435 @ main (PNGLsbMultiColorChannel.java:128) Performing PNG LSB extraction
07:55:30.766 @ main (PayloadExtractor.java:145) Payload of 117 bytes to be extracted
07:55:30.769 @ main (PayloadExtractor.java:83) Unpacking payload from 117 extracted bytes
07:55:31.168 @ main (PayloadExtractor.java:104) Unpacked 106 bytes of payload
Extracting completed
Extracted message: Here is your colors:
1196,152
818,504
167,465
1424,680
786,309
448,383
1198,302
187,43
341,280
27,477

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from PIL import Image

ps = []
with open("colors") as f:
    for line in f:
        ps.append(tuple(map(int, line.strip().split(','))))

t = Image.open("Trip_to_Hoi_An.png")
pix = t.load()
vs = []
for x, y in ps:
    print(pix[x,y])
    vs += list(pix[x,y])

print(bytes(vs))
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** (119, 51, 76)
(67, 48, 109)
(51, 95, 116)
(48, 95, 72)
(79, 73, 95)
(65, 78, 95)
(52, 110, 99)
(49, 51, 110)
(116, 95, 116)
(48, 119, 110)
[119, 51, 76, 67, 48, 109, 51, 95, 116, 48, 95, 72, 79, 73, 95, 65, 78, 95, 52, 110, 99, 49, 51, 110, 116, 95, 116, 48, 119, 110]```

Which gives us the flag.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Flag: `w3LC0m3_t0_HOI_AN_4nc13nt_t0wn`

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/misc01/writeup.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/misc01/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
