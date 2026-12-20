# HackCTF — Lights Out (200 pts) — Full Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC46802743D35DA4`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Lights_out/lights_out_writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Lights_out/lights_out_writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Goal: learn what the file is, how it is structured, and whether anything is obviously hidden. Findings: GIF image data, version 89a, 264 x 264 A NETSCAPE2.0 application extension (infinite looping, explains "loops forever") A GIF comment: nothing to see here (suspicious; later shown to be a decoy) Roughly 460 KB for 40 frames, which is large for an all-black animation

## Concept

Reproduce the documented solution for HackCTF — Lights Out (200 pts) — Full Writeup and recover the flag.

## Objective

Reproduce the documented solution for HackCTF — Lights Out (200 pts) — Full Writeup and recover the flag.

## Prerequisites

- file, strings, openssl Python: Pillow, NumPy, SciPy, OpenCV A small custom GIF parser and LZW decoder

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/8 snippets parsed; none executed.

## Indicators

- 1. Solution Overview
- 2. Step 1 — Initial Triage
- Frame inspection with Pillow
- 3. Step 2 — Parse the GIF Structure Manually

## Tools

python, strings, file, openssl

## Phases

### exploitation: 1. Solution Overview

Perform the documented 1. Solution Overview step.

Documented artifact:
static.gif
 ├── 40 frames of near-black binary noise (palette idx 0 = #000000, idx 1 = #010101)
 │     └── frames 9 and 31 are secretly related
 │           └── XOR(frame9, frame31) = QR code (v2, 25x25, 8px modules, finder patterns erased)
 │                 └── repair finders -> decode -> "ph4nt0m-sign4l-7731"
 └── 64 bytes appended after the GIF trailer (0x3B)
       └── "Salted__" OpenSSL blob
             └── AES-256-CBC + PBKDF2, password = QR text
                   └──

### analysis: 2. Step 1 — Initial Triage

Goal: learn what the file is, how it is structured, and whether anything is obviously hidden. Findings: GIF image data, version 89a, 264 x 264 A NETSCAPE2.0 application extension (infinite looping, explains "loops forever") A GIF comment: nothing to see here (suspicious; later shown to be a decoy) Roughly 460 KB for 40 frames, which is large for an all-black animation

```bash
ls -l static.gif
file static.gif
strings -n 6 static.gif | head
```

### analysis: Frame inspection with Pillow

Result: 40 frames, each with only 2 unique colors, pixel values 0 and 1 Frame durations vary between 40, 50 and 60 ms So the image is not empty: each frame is a binary pattern with colors (0,0,0) and (1,1,1). They are visually indistinguishable from pure black. This is the meaning of "Black isn't always empty." Amplifying a frame (pixel * 255) shows what looks like pure random noise.

```python
from PIL import Image, ImageSequence
import numpy as np

im = Image.open('static.gif')
print(im.size, im.mode, im.n_frames, im.info)

for i, f in enumerate(ImageSequence.Iterator(im)):
    a = np.array(f.convert('RGB'))
    print(i, f.info['duration'], a.min(), a.max(), len(np.unique(a.reshape(-1,3), axis=0)))
```

**Expected:** shows what looks like pure random noise.

### analysis: 3. Step 2 — Parse the GIF Structure Manually

Pillow hides low-level details, so I parsed the blocks by hand to look for trailing data, extra extensions and odd palettes. Findings: This is the *"file is heavier than it should be"* clue. A GIF decoder stops at the 0x3B trailer, so anything after it is invisible to viewers.

```python
import struct
d = open('static.gif','rb').read()
p = 6
w,h,flags,bg,asp = struct.unpack('<HHBBB', d[p:p+7]); p += 7
if flags & 0x80:
    n = 3 * (2 ** ((flags & 7) + 1)); p += n         # global color table
while p < len(d):
    b = d[p]
    if b == 0x3B:
        print('trailer at', p, 'remaining bytes:', len(d) - p - 1); break
    ...   # walk extension (0x21) and image (0x2C) blocks
```

### exfiltration: Dumping the trailing bytes

Salted is the magic header of openssl enc output. The layout is: 8 bytes: magic Salted 8 bytes: salt 48 bytes: ciphertext (3 AES blocks, so the plaintext is 33 to 47 bytes, which fits a flag) I saved it: Conclusion so far: the flag is encrypted and a password is needed. The password must be hidden somewhere else in the GIF.

```python
tail = d[460588:]
print(tail[:8])   # b'Salted__'
```

**Expected:** output.

### exfiltration: Dumping the trailing bytes (command 2)

Salted is the magic header of openssl enc output. The layout is: 8 bytes: magic Salted 8 bytes: salt 48 bytes: ciphertext (3 AES blocks, so the plaintext is 33 to 47 bytes, which fits a flag) I saved it: Conclusion so far: the flag is encrypted and a password is needed. The password must be hidden somewhere else in the GIF.

Documented artifact:
53616c7465645f5f 29bea422e923c037 ...
S a l t e d _ _

**Expected:** output.

### exfiltration: Dumping the trailing bytes (command 3)

Salted is the magic header of openssl enc output. The layout is: 8 bytes: magic Salted 8 bytes: salt 48 bytes: ciphertext (3 AES blocks, so the plaintext is 33 to 47 bytes, which fits a flag) I saved it: Conclusion so far: the flag is encrypted and a password is needed. The password must be hidden somewhere else in the GIF.

```python
open('blob.bin','wb').write(d[460588:])
```

**Expected:** output.

### analysis: 4. Step 3 — Password Guessing (Dead End)

I first tried the obvious candidates against several OpenSSL configurations: Passwords: nothing to see here, lights out, black, static, HackCTF, 3AM, surveillance, etc. Ciphers: aes-128/192/256-cbc, aes-256-ecb, aes-256-ctr KDFs: legacy MD5, SHA-256, -pbkdf2 with several iteration counts No candidate worked. The comment was therefore a decoy, and the password had to be recovered from the image data.

```bash
openssl enc -d -aes-256-cbc -pbkdf2 -in blob.bin -pass pass:"nothing to see here"
```

### analysis: 5. Step 4 — Frame Durations (Dead End)

The durations take exactly three values (40, 50, 60 ms) over 40 frames, which looks designed. I converted them to ternary: I tried: Groups of 5 trits turned into 8 bytes Groups of 3 trits mapped to letters (a-z) All 6 permutations of the 40/50/60 to 0/1/2 mapping, forward and reversed, with offsets 0-4 Morse (40 = dot, 60 = dash, 50 = separator) Binary (40 = 0, 60 = 1, ignoring 50) None produced readable output (e.g. fsesitwypygid, E7/?T/G?I). The durations are just random jitter that makes the

**Expected:** 0122000112000222012112201202200200220100

### analysis: 6.3 Raw palette indices (Dead End)

Because palette entries 2-255 are all black, I suspected pixels with index above 1 might hide data after an RGB conversion. Pillow returned inconsistent frame modes, so I wrote my own GIF LZW decoder to read raw indices: Result: only indices 0 and 1 exist (about 1,394,315 zeros and 1,393,525 ones). There is no hidden palette data, so the secret is in the arrangement of the bits.

```python
def lzw_decode(data, mcs, npix):
    clear = 1 >= codesize; bits -= codesize
        if code == clear:
            table = [bytes([i]) for i in range(clear)] + [b'', b'']
            codesize = mcs + 1; prev = None; continue
        if code == eoi: break
        if prev is None:
            entry = table[code]; out += entry; prev = entry; continue
        entry = table[code] if code < len(table) else prev + prev[:1]
        out += entry
        table.append(prev + entry[:1])
        if len(table) == (1 << codesize) and codesize < 12: codesize += 1
        prev = entry
    return bytes(out[:npix])
```

**Expected:** returned inconsistent frame modes, so I wrote my own GIF LZW decoder to read raw indices: Result: only indices 0 and 1 exist (about 1,394,315 zeros and 1,393,525 ones).

### analysis: 7. Step 6 — The Breakthrough: Duplicate Rows

Truly random 264-bit rows essentially never repeat. I checked for repeated rows across all 40 x 264 = 10,560 rows: 64 duplicate rows, all between frame 9 and frame 31. A pairwise comparison of every frame pair confirmed it: Frames 9 and 31 agree on about 78% of their pixels. All other pairs agree on about 50%. That is only possible if one is derived from the other.

```python
import collections
d = collections.defaultdict(list)
for t in range(40):
    for r in range(264):
        d[I[t, r].tobytes()].append((t, r))
groups = [v for v in d.values() if len(v) > 1]
print(len(groups))   # 64
```

### analysis: 7. Step 6 — The Breakthrough: Duplicate Rows (command 2)

Truly random 264-bit rows essentially never repeat. I checked for repeated rows across all 40 x 264 = 10,560 rows: 64 duplicate rows, all between frame 9 and frame 31. A pairwise comparison of every frame pair confirmed it: Frames 9 and 31 agree on about 78% of their pixels. All other pairs agree on about 50%. That is only possible if one is derived from the other.

Documented artifact:
(0.782, frame 9, frame 31)     <- outlier
(0.507, frame 6, frame 12)     <- baseline noise is ~0.50
...

## Lessons Learned

- Do not convert GIFs to RGB blindly.
- Look at raw palette indices, and parse the container for trailing data.
- Check for structure in "noise." Duplicate rows, pairwise frame similarity and XOR between frames are quick tests that expose engineered relationships.
- Modules on an 8x8 grid in a difference image usually means a QR code, and the module count tells you the version (33 = 25 + 2 x 4 means version 2).
- A QR code that does not scan may just lack finder patterns.
- Try -pbkdf2 first on modern challenges.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Lights_out/lights_out_writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Lights_out/lights_out_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
