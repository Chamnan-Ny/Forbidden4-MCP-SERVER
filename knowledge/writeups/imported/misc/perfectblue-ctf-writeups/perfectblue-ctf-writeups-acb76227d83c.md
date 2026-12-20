# reeding 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7A5BEC56E151DA6`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/reeding-300/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/reeding-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017
**Difficulty:** 

## Description

We can obviously seem some binary data the top of this dithered image. It sticks out like a sore thumb. So we extract it with PIL: Now Let's apply some critical thinking skills for a moment. The challenge text refers to error correcting codes and the name suggests this is Reed-Solomon. That makes sense as Reed-Solomon is extremely popular. So let's just straight up google 'ctf reed-solomon' We can see that this question is more-or-less adapted from Google CTF 2016. So this is a 'BS' question. Adapting their solution: We have to brute force around a bit for the length of the flag and the length of the ECC, but we get 117 and 43 respectively. So: If you can read this then you must be very good at reeding, I guess youve earned this: <REDACTED_FLAG>

## Concept

We can obviously seem some binary data the top of this dithered image. It sticks out like a sore thumb. So we extract it with PIL: Now Let's apply some critical thinking skills for a moment. The challenge text refers to error correcting codes and the name suggests this is Reed-Solomon. That makes sense as Reed-Solomon is extremely popular. So let's just straight up google 'ctf reed-solomon' We can see that this question is more-or-less adapted from Google CTF 2016. So this is a 'BS' question. Adapting their solution: We have to brute force around a bit for the length of the flag and the length of the ECC, but we get 117 and 43 respectively. So: If you can read this then you must be very good at reeding, I guess youve earned this: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for reeding 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from PIL import Image

a = Image.open('homework.png').convert('RGB')
width, height = a.size

bitstream = ''
for y in range(0, 5):
    for x in range(0, width):
        r,g,b = a.getpixel((x,y))
        # print '%d %d %d %d %d' % (x, y, r,g,b)
        if r == 0:
            bitstream += '0'
        else:
            bitstream += '1'

numhex = []
for b in grouper(bitstream, 8, '1'):
    numhex.append(int(''.join(b),2),)
bitstream = numhex
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from reedsolo import *

i = 43
msglen = 117
totallen = msglen+i
copy = bitstream[0:totallen]
try:
    out = RSCodec(i,totallen).decode(copy)
    print out
except Exception as e:
    print e
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/reeding-300/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/reeding-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
