# VSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F2E192CD53A906E`
> Repository: Nu1LCTF/n1ctf-2020
> Original path: CRYPTO/VSS/README.md
> Source: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/CRYPTO/VSS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** N 1 CTF 2020
**Difficulty:** 

## Description

Predict python's random then recover the origin image.

## Concept

Predict python's random then recover the origin image.

## Objective

Reproduce the documented solution for VSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

Predict python's random then recover the origin image.

```python
from PIL import Image
from randcrack import RandCrack
import random
share = Image.open('share2.png')
width = share.size[0]//2
res = Image.new('L', (width, width))
bits = ''
for idx in range(width*width-624*32, width*width):
    i, j = idx//width, idx % width
    if share.getpixel((2*j, 2*i)) == 255:
        bits += '0'
    else:
        bits += '1'
rc = RandCrack()
for i in range(len(bits), 0, -32):
    rc.submit(int(bits[i-32:i], 2))
flipped_coins = [int(bit)
                 for bit in bin(rc.predict_getrandbits(width*width-624*32))[2:].zfill(width*width-624*32)] + list(map(int, bits))

data = []

for idx in range(width*width):
    i, j = idx//width, idx % width
    if share.getpixel((2*j, 2*i)) == 255:
        data.append(0 if flipped_coins[idx] else 255)
    else:
        data.append(255 if flipped_coins[idx] else 0)

res.putdata(data)
res.save('ans.png')
```

## Source

- Repository: `Nu1LCTF/n1ctf-2020`
- Path: `CRYPTO/VSS/README.md`
- Commit: `f94ed856f201171b6e9978b3b22a087a7b3e744e`
- URL: https://github.com/Nu1LCTF/n1ctf-2020/blob/f94ed856f201171b6e9978b3b22a087a7b3e744e/CRYPTO/VSS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
