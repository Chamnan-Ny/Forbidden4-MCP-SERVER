# red

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCD3C09D4F2561E8`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/red.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/red.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2025
**Difficulty:** 

## Description

Challenge Name: RED Category: Forensics Difficulty: Easy Platform: picoCTF 2025 Author: SHUAILIN PAN (LECONJUROR) Date: 24-02-26

## Concept

Reproduce the documented solution for red and recover the flag.

## Objective

Reproduce the documented solution for red and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- 3.1 Download the Image
- 3.2 Inspect the Image
- 3.3 Inspect Pixel Values
- 3.3 Inspect Pixel Values (command 2)

## Tools

wget, python, strings, file, exiftool

## Phases

### analysis: 3.1 Download the Image

Perform the documented 3.1 Download the Image step.

```bash
wget /red.png
```

### analysis: 3.2 Inspect the Image

Nothing found in metadata or strings — the flag is hidden in pixel data.

```bash
exiftool red.png
strings red.png | grep picoCTF
```

### analysis: 3.3 Inspect Pixel Values

Output reveals: Every channel uses only two values — perfectly binary:

```python
from PIL import Image

img = Image.open('red.png')
pixels = list(img.getdata())
print(f"Size: {img.size}, Mode: {img.mode}")
print(f"Unique red values: {sorted(set(p[0] for p in pixels))}")
for i, p in enumerate(pixels[:5]):
    print(f"Pixel {i}: {p}")
```

### analysis: 3.3 Inspect Pixel Values (command 2)

Output reveals: Every channel uses only two values — perfectly binary:

Documented artifact:
Size: (128, 128), Mode: RGBA
Unique red values: [254, 255]
Pixel 0: (254, 1, 1, 254)
Pixel 1: (254, 0, 1, 255)
...

### exfiltration: 3.4 Extract Bits from All Channels

Output:

```python
from PIL import Image

img = Image.open('red.png')
pixels = list(img.getdata())

# Combine all 4 channels as bits per pixel
bits = ""
for pixel in pixels:
    bits += '1' if pixel[0] == 255 else '0'  # Red
    bits += str(pixel[1] & 1)                 # Green
    bits += str(pixel[2] & 1)                 # Blue
    bits += '1' if pixel[3] == 255 else '0'  # Alpha

# Convert bits to characters
chars = []
for i in range(0, len(bits), 8):
    byte = bits[i:i+8]
    if len(byte) == 8:
        chars.append(chr(int(byte, 2)))

result = ''.join(chars)
print(result[:100])
```

### exfiltration: 3.4 Extract Bits from All Channels (command 2)

Output:

Documented artifact:
cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==

### exploitation: 3.5 Base64 Decode the Result

Output:

```bash
echo "cGljb0NURntyM2RfMXNfdGgzX3VsdDFtNHQzX2N1cjNfZjByXzU0ZG4zNTVffQ==" | base64 -d ; echo
```

### exploitation: 3.5 Base64 Decode the Result (command 2)

Output:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/red.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/red.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
