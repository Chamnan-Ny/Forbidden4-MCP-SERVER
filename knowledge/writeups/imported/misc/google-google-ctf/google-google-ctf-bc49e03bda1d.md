# Google CTF 2023 - RE: PNG2 writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F793318A69EE305`
> Repository: google/google-ctf
> Original path: 2023/quals/rev-png2/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-png2/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023
**Difficulty:** 

## Description

The encoding algorithm can be outlined as follows: 1. Pixels are shuffled. 2. For each row in the image, we choose one of 11 functions to apply to the pixels as an additional encoding/obfuscation step. The functions use pixel values from the same and previous row. 3. The resulting data is compressed with zlib.

## Concept

The encoding algorithm can be outlined as follows: 1. Pixels are shuffled. 2. For each row in the image, we choose one of 11 functions to apply to the pixels as an additional encoding/obfuscation step. The functions use pixel values from the same and previous row. 3. The resulting data is compressed with zlib.

## Objective

Reproduce the documented solution for Google CTF 2023 - RE: PNG2 writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Decoding Rows
- Unshuffling Pixels
- Full Code
- Full Code (command 2)

## Tools

python, file, ghidra

## Phases

### exploitation: Decoding Rows

There are 11 encoding functions we need to revert. The first byte of each row in the png2 format denotes which function was used to encode it.

```python
def decode_0(*args):
    return args[1] ^ args[0]

def decode_1(*args):
    return args[2] ^ args[0]

def decode_2(*args):
    return args[3] ^ args[1] ^ args[2] ^ args[0]

def decode_3(*args):
    return args[0] + args[4]

def decode_4(*args):
    return args[0] + args[5]

def decode_5(*args):
    return args[4] ^ args[0]

def decode_6(*args):
    return args[0] ^ args[5]

def decode_7(*args):
    return args[5] ^ args[4] ^ args[1] ^ args[0]

def decode_8(*args):
    return args[0] + args[1]

def decode_9(*args):
    return args[0] + args[2]

def decode_10(*args):
    return args[0]

decode_fns = {
    0xe0: decode_0, 
    0xe1: decode_1,
    0xe2: decode_2,
    0xe3: decode_3,
    0xe4: decode_4,
    0xe5: decode_5,
    0xe6: decode_6,
    0xe7: decode_7,
    0x01: decode_8,
    0x02: decode_9,
    0x00: decode_10,
}
```

### analysis: Unshuffling Pixels

I didn't recognize the algorithm that shuffles the pixels, but it didn't matter. To save time, I copied the decompiled C pseudo code from Ghidra and translated it to Python. The result is ugly but it seems to work.

```python
def shuffle_seq(width):
    exponent = int(math.log2(width))
    lastIdx = (width * width) - 1
    idx = 0
    gotoLAB_00101e5d = 0;
    gotoLAB_00101e91 = 0;
    gotoLAB_00101e83 = 0;
    while True:
        uVar10 = idx & 0xffffffff;
        if (width != 1):
            bVar16 = 0;
            bVar11 = 1;
            bVar14 = 0;
            while True:
                while True:
                    if not gotoLAB_00101e83:
                        uVar3 = (uVar10 >> 1) & 1;
                        sVar2 = uVar3;
                        if (((uVar3 ^ uVar10) & 1) != 0):
                            break;
                        bVar15 = bVar16;
                        if (sVar2 == 0):
                            # goto LAB_00101e5d;
                            gotoLAB_00101e5d = 1;
                            break;
                        bVar14 = (bVar11 - 1) - bVar14;
                        bVar15 = (bVar11 - 1) - bVar16;
                    # LAB_00101e83:
                    gotoLAB_00101e83 = 0;
                    bVar16 = bVar14 + bVar11;
                    bVar11 = bVar11 * 2;
                    uVar10 = (uVar10 >> 2);
                    bVar14 = bVar15;
                    if (width > 2);
                bVar14 = bVar15;
                if not bVar11 < width:
                    break
            # LAB_00101e91:
            gotoLAB_00101e91 = 0;
            puVar7 = (bVar15 << (exponent & 0x1f) | bVar16);
        yield puVar7
        isNotEnd = lastIdx != idx;
        idx = idx + 1;
        if not isNotEnd:
            break
```

**Expected:** The result is ugly but it seems to work.

### analysis: Full Code

Finally, I pieced everything together to restore the flag PPM file. Note that I missed that the image's dimensions are encoded in the png2 file format; instead I solved x * (3x + 1) = raw_image_bytes_len for x, which is the image's width and height. Usage:

```python
import math
import sys
import zlib

def decode_0(*args):
    return args[1] ^ args[0]

def decode_1(*args):
    return args[2] ^ args[0]

def decode_2(*args):
    return args[3] ^ args[1] ^ args[2] ^ args[0]

def decode_3(*args):
    return args[0] + args[4]

def decode_4(*args):
    return args[0] + args[5]

def decode_5(*args):
    return args[4] ^ args[0]

def decode_6(*args):
    return args[0] ^ args[5]

def decode_7(*args):
    return args[5] ^ args[4] ^ args[1] ^ args[0]

def decode_8(*args):
    return args[0] + args[1]

def decode_9(*args):
    return args[0] + args[2]

def decode_10(*args):
    return args[0]

decode_fns = {
    0xe0: decode_0, 
    0xe1: decode_1,
    0xe2: decode_2,
    0xe3: decode_3,
    0xe4: decode_4,
    0xe5: decode_5,
    0xe6: decode_6,
    0xe7: decode_7,
    0x01: decode_8,
    0x02: decode_9,
    0x00: decode_10,
}

def find_image_width(target_size):
    for i in range(target_size):
        size = i*(i*3+1)
        if size == target_size:
            return i
    assert False

def get_encoded_pixel(data, width, x, y):
    row_size = 1 + width*3

    b = data[1 + x*3 + row_size*y]
    g = data[1 + x*3 + 1 + row_size*y]
    r = data[1 + x*3 + 2 + row_size*y]
    return (b, g, r)

def get_decoded_pixel(image, width, x, y):
    return image[y*width+x]

def shuffle_seq(width):
    exponent = int(math.log2(width))
    lastIdx = (width * width) - 1
    idx = 0
    gotoLAB_00101e5d = 0;
    gotoLAB_00101e91 = 0;
    gotoLAB_00101e83 = 0;
    while True:
        uVar10 = idx & 0xffffffff;
        if (width != 1):
            bVar16 = 0;
            bVar11 = 1;
            bVar14 = 0;
            while True:
                while True:
                    if not gotoLAB_00101e83:
                        uVar3 = (uVar10 >> 1) & 1;
                        sVar2 = uVar3;
                        if (((uVar3 ^ uVar10) & 1) != 0):
                            break;
                        bVar15 = bVar16;
                        if (sVar2 == 0):
                            # goto LAB_00101e5d;
                            gotoLAB_00101e5d = 1;
                            break;
                        bVar14 = (bVar11 - 1) - bVar14;
                        bVar15 = (bVar11 - 1) - bVar16;
                    # LAB_00101e83:
                    gotoLAB_00101e83 = 0;
                    bVar16 = bVar14 + bVar11;
                    bVar11 = bVar11 * 2;
                    uVar10 = (uVar10 >> 2);
                    bVar14 = bVar15;
                    if (width > 2);
                bVar14 = bVar15;
                if not bVar11  0:
                prev_row_pixel = get_decoded_pixel(image, width, x, y - 1)
                prev_row_px = get_decoded_pixel(image, width, x, y - 1)
            
            if x > 0:
                prev_px = get_decoded_pixel(image, width, x - 1, y)
                i
```

### analysis: Full Code (command 2)

Finally, I pieced everything together to restore the flag PPM file. Note that I missed that the image's dimensions are encoded in the png2 file format; instead I solved x * (3x + 1) = raw_image_bytes_len for x, which is the image's width and height. Usage:

```bash
python3 png2decode.py flag.png2 flag.ppm
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/rev-png2/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/rev-png2/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
