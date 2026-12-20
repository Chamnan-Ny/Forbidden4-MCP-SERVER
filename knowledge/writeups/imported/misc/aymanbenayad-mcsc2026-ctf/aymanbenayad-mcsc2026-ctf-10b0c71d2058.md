# brokenqr

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A9A7B332F50F189`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: misc/brokenqr/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/brokenqr/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "I spilled black-ish ink on my QR code, can you help me recover it? The flag is DATA wrapped in INSEC{}, so if DATA = F4K3FL4G, then the flag would be <REDACTED_FLAG>." The file brokenqr.png was provided.

## Concept

Description: "I spilled black-ish ink on my QR code, can you help me recover it? The flag is DATA wrapped in INSEC{}, so if DATA = F4K3FL4G, then the flag would be <REDACTED_FLAG>." The file brokenqr.png was provided.

## Objective

Reproduce the documented solution for brokenqr and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

python, file

## Phases

### analysis: Writeup

We are given a 25x25 PNG file that looks like an obfuscated QR code. First, we need to separate the "black-ish ink" from the real black pixels of the QR code. As stated in the description, the obfuscation does not use pure black: the black‑ish color is (0, 0, 1), while real QR code pixels are (0, 0, 0). For better visibility, we recolor the black‑ish pixels in blue using a small Python script. Then, we restore the fixed parts of a 25x25 QR code: finder patterns, alignment patterns, and timing pa

```python
from PIL import Image
input_path = "brokenqr.png"
output_path = "blue.png"
img = Image.open(input_path).convert("RGB")
pixels = img.load()
width, height = img.size
for x in range(width):
    for y in range(height):
        if pixels[x, y] == (0, 0, 1):
            pixels[x, y] = (0, 0, 255)
img.save(output_path)
```

### analysis: Writeup (command 2)

We are given a 25x25 PNG file that looks like an obfuscated QR code. First, we need to separate the "black-ish ink" from the real black pixels of the QR code. As stated in the description, the obfuscation does not use pure black: the black‑ish color is (0, 0, 1), while real QR code pixels are (0, 0, 0). For better visibility, we recolor the black‑ish pixels in blue using a small Python script. Then, we restore the fixed parts of a 25x25 QR code: finder patterns, alignment patterns, and timing pa

```python
import sys
import reedsolo

reedsolo.init_tables(0x11d)

qr_bytes = '''
00100000
10010010
01010011
10100100
01111111
01011010
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
00000000
11101100
00010001
11101100
00010001
11101100
00010001
11101100
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
01100000
01001100
00011000
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
00111000
00001110
01100111
10101001
11010010
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
xxxxxxxx
'''.split()

b = bytearray()
erasures = []

for i, bits in enumerate(qr_bytes):
    if 'x' in bits:
        erasures.append(i)
        b.append(0)  
    else:
        b.append(int(bits, 2))

nsym = 22  

try:
    mes, ecc, errata_pos = reedsolo.rs_correct_msg(b, nsym, erase_pos=erasures)
    for c in mes:
        print('{:08b}'.format(c))
except reedsolo.ReedSolomonError as e:
    print("Erreur RS :", e)
```

### analysis: Writeup (command 3)

We are given a 25x25 PNG file that looks like an obfuscated QR code. First, we need to separate the "black-ish ink" from the real black pixels of the QR code. As stated in the description, the obfuscation does not use pure black: the black‑ish color is (0, 0, 1), while real QR code pixels are (0, 0, 0). For better visibility, we recolor the black‑ish pixels in blue using a small Python script. Then, we restore the fixed parts of a 25x25 QR code: finder patterns, alignment patterns, and timing pa

```python
import sys

ALPHANUM_MAP = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:"
input_file = sys.argv[1] if len(sys.argv) > 1 else "correctedtext.txt"
with open(input_file) as f:
    all_bits = "".join(line.strip() for line in f if line.strip())

num_chars = int(all_bits[4:13], 2)
data_bits = all_bits[13:]

result = ""
pos = 0

while num_chars:
    if num_chars >= 2:
        v = int(data_bits[pos:pos+11], 2)
        result += ALPHANUM_MAP[v // 45] + ALPHANUM_MAP[v % 45]
        pos += 11
        num_chars -= 2
    else:
        v = int(data_bits[pos:pos+6], 2)
        result += ALPHANUM_MAP[v]
        pos += 6
        num_chars -= 1

print(result)
```

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `misc/brokenqr/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/brokenqr/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
