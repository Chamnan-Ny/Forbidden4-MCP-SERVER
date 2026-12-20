# CTF Misc - Advanced Encodings & Specialized Formats - Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D7E792180EB5DC5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#binary-grid-text-to-qr-image-xor-key-pragyan-ctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A text file contains only 0 and 1 characters (often one per line or with random line breaks). Strip whitespace, verify the length is a perfect square (or a known W*H), render as a pixel grid, and decode with pyzbar. The QR payload is hex-encoded and must be XORed with a repeating key (commonly flag or the challenge name) to reveal the flag.

## Concept

Apply the documented Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A text file contains only 0 and 1 characters (often one per line or with random line breaks). Strip whitespace, verify the length is a perfect square (or a known W*H), render as a
- Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019)

## Tools

python, file

## Phases

### analysis: Recognize Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019)

A text file contains only 0 and 1 characters (often one per line or with random line breaks). Strip whitespace, verify the length is a perfect square (or a known W*H), render as a pixel grid, and decode with pyzbar. The QR payload is hex-encoded and must be XORed with a repeating key (commonly flag or the challenge name) to reveal the flag.

### exploitation: Binary Grid Text to QR Image + XOR Key (Pragyan CTF 2019)

Apply the documented binary grid text to qr image + xor key (pragyan ctf 2019) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image, ImageDraw
from pyzbar.pyzbar import decode

raw = open('01qr').read()
bits = ''.join(c for c in raw if c in '01')
# Guess dimensions
import math
n = int(math.isqrt(len(bits)))
assert n * n == len(bits), f'not square: {len(bits)}'

scale = 5
img = Image.new('RGB', (n * scale, n * scale), (255, 255, 255))
d = ImageDraw.Draw(img)
for i in range(n):
    for j in range(n):
        if bits[i * n + j] == '0':           # 0 == black in this challenge
            d.rectangle((j*scale, i*scale,
                         j*scale + scale, i*scale + scale), fill=(0, 0, 0))
img.save('qr.png')

hexstr = decode(img)[0].data.decode()
ct = bytes.fromhex(hexstr)
key = b'flag'
pt = bytes(b ^ key[i % len(key)] for i, b in enumerate(ct))
print(pt)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#binary-grid-text-to-qr-image-xor-key-pragyan-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
