# image abomination [UMDCTF 2024]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61CA486E958CB875`
> Repository: url/dothidden-xyz-2b835a9f0e
> Original path: https://dothidden.xyz/ctfs/umdctf_2024/image_abomination/
> Source: https://dothidden.xyz/ctfs/umdctf_2024/image_abomination/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

paul gave his mentat an encrypted thirst trap jpeg bitstream. the mentat was supposed to decrypt and give to chani, but he must’ve corrupted it along the way. can you help chani thirst over paul?

## Concept

paul gave his mentat an encrypted thirst trap jpeg bitstream. the mentat was supposed to decrypt and give to chani, but he must’ve corrupted it along the way. can you help chani thirst over paul?

## Objective

Reproduce the documented solution for image abomination [UMDCTF 2024] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

While exploring the jpeg, Koyossu found this cool script for jpeg analysis. We opened the image in GIMP and we got an error that said unexpected marker f7 or something like that. We deduced there might be weird markers in the jpeg that were corrupting it. So we removed any unknown markers, after identifying them with jpegdump.py: You can see the weird unrecognized markers at lines 13, 15, 17, 19, 23… We also notice the APP4 marker, ffe4. I’m unsure if that’s normal, but we deduced that APP4 mark

**Expected:** $ ./jpegdump.py --dump flag.jpg 
File: flag.jpg
  1 p=0x00000000 d=0: m=ffd8 SOI
  2 p=0x00000002 d=0: m=ffe0 APP0  l=   16 e=2.352746 a=19.538462
  3 p=0x00000014 d=0: m=ffe2 APP2  l=  688 e=4.046972 a=39.554745
  4 p=0x000002c6 d=0: m=ffdb DQT   l=   67 e=0.114676 a=0.015625 remark: 65/65 = 1.000000
  5 p=0x0000030b d=0: m=ffdb DQT   l=   67 e=0.000000 a=0.000000 remark: 65/65 = 1.000000
  6 p=0x00000350 d=0: m=ffc0 SOF0  l=   17 e=2.689246 a=9.071429 remark: p=8 h=1024 w=2048 c=3
  7 p=0x00000363 d=0: m=ffc4 DHT   l=   31 e=2.815937 a=0.750000
  8 p=0x00000384 d=0: m=ffc4 DHT   l=  181 e=7.270047 a=13.168539
  9 p=0x0000043b d=0: m=ffc4 DHT   l=   31 e=2.799180 a=0.642857
 10 p=0x0000045c d=0: m=ffc4 DHT   l=  181 e=7.243483 a=18.140449
 11 p=0x00000513 d=0: m=ffdd DRI   l=    4 e=1.000000 a=16.000000
 12 p=0x00000519 d=0: m=ffda SOS   l=   12 e=2.446439 a=21.222222
                                  entropy-coded data: l=94290 e=7.911588 a=86.362449 #ff00=947
 13 p=0x00017579 d=0: m
...
#!/usr/bin/env python3

delete_this 
=
 [
0x61
, 
0xf7
, 
0x99
, 
0x52
, 
0x5d
, 
0xcb
]

img 
=
 open(
"./flag.jpg"
, 
"rb"
)
.
read()

new_img 
=
 []

skip_two 
=
 
False
 
# skip two bytes

fo

## Source

- Repository: `url/dothidden-xyz-2b835a9f0e`
- Path: `https://dothidden.xyz/ctfs/umdctf_2024/image_abomination/`
- Commit: ``
- URL: https://dothidden.xyz/ctfs/umdctf_2024/image_abomination/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
