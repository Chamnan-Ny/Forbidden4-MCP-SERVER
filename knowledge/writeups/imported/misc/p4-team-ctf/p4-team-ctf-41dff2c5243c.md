# Starbyte (misc, 200p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB3684C395456D02`
> Repository: p4-team/ctf
> Original path: 2017-05-18-confidence-finals/starbyte/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/starbyte/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017 05 18 Confidence Finals
**Difficulty:** 

## Description

Public 2017 05 18 confidence finals write-up for Starbyte (misc, 200p).

## Concept

Public 2017 05 18 confidence finals write-up for Starbyte (misc, 200p).

## Objective

Reproduce the documented solution for Starbyte (misc, 200p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import wave, array

f = wave.open('starbyte')

new_wave = True

sum = 0
num = 0

tmp_out = ""
out = ""

f_out = ""

binary = open("binary", "w")

tot = 0
out = []
NNN = 10
for s in array.array('h', f.readframes(f.getnframes())):
    if s  20000:
                tmp_out += "1"
                binary.write("1")
            else:
                tmp_out += "0"
                binary.write("0")

            #if len(tmp_out) == 5:
            #    f_out += chr(int(tmp_out, 2))
            #    tmp_out = ""

            tot += 1
            if len(tmp_out) == NNN:
                #f_out += chr(int(tmp_out, 2))
                out.append(int(tmp_out, 2))
                tmp_out = ""

        sum = 0
        num = 0
        new_wave = True
    else:
        sum += s
        num += 1
        new_wave = False

import string
charset = string.digits + string.lowercase
x = ''
outd = out
K = ''
for o in out:
    kek = ('000000000000000' + bin(o)[2:])[-10:][:-2]
    i = kek[::-1]
    i = int(i, 2)
    K += chr(i)

print K
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
LINE 612 437 612 425
LINE 650 211 650 223
CRCL 437 312 3
LINE 779 355 779 393
LINE 783 355 795 355
LINE 612 501 612 489
LINE 454 308 454 299
LINE 589 311 587 320
LINE 811 393 799 393
LINE 472 501 456 501
LINE 612 441 650 441
LINE 612 629 612 617
LINE 960 720 0 720
LINE 368 314 368 308
LINE 650 243 650 255

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from PIL import Image, ImageDraw

im = Image.new("RGB", (1000, 1000), "black")
draw = ImageDraw.Draw(im)

data = open('cmds.txt').read()
data = data.split('\n')

for l in data:
    print l
    cmd = l.split(' ')
    if cmd[0] == 'LINE':
        a, b, c, d = cmd[1:]
        a, b, c, d = int(a), int(b), int(c), int(d)
        draw.line([(a, b), (c, d)], 'white')
    elif cmd[0] == 'CRCL':
        a, b, c = cmd[1:]
        a, b, c = int(a), int(b), int(c)
        draw.arc([(a-c, b-c), (a+c, b+c)], 0, 360, 'white')
    elif cmd[0] == 'RECT':
        a, b, c, d = cmd[1:]
        a, b, c, d = int(a), int(b), int(c), int(d)
        draw.rectangle([(a, b), (c, d)], 'white')

im.save('out.png')
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-05-18-confidence-finals/starbyte/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-05-18-confidence-finals/starbyte/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
