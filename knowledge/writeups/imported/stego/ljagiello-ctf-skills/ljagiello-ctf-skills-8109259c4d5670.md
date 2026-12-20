# CTF Forensics - Advanced Steganography - Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA0D628289EEAC54`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#cross-channel-multi-bit-lsb-steganography-apoorvctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Beneath the Armor): Standard LSB tools (zsteg, stegsolve) fail because different bit positions are used per RGB channel: Red channel bit 0, Green channel bit 1, Blue channel bit 2.

## Concept

Apply the documented Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Beneath the Armor): Standard LSB tools (zsteg, stegsolve) fail because different bit positions are used per RGB channel: Red channel bit 0, Green channel bit 1, Blue channel bit 2
- Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026)

## Tools

python, zsteg

## Phases

### analysis: Recognize Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026)

(Beneath the Armor): Standard LSB tools (zsteg, stegsolve) fail because different bit positions are used per RGB channel: Red channel bit 0, Green channel bit 1, Blue channel bit 2.

### exploitation: Cross-Channel Multi-Bit LSB Steganography (ApoorvCTF 2026)

Apply the documented cross-channel multi-bit lsb steganography (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image

img = Image.open("challenge.png")
pixels = img.load()
bits = []
for y in range(img.height):
    for x in range(img.width):
        r, g, b = pixels[x, y][:3]
        bits.append((r >> 0) & 1)  # Red: bit 0
        bits.append((g >> 1) & 1)  # Green: bit 1
        bits.append((b >> 2) & 1)  # Blue: bit 2

# Pack 3 bits per pixel into bytes
data = bytearray()
for i in range(0, len(bits) - 7, 8):
    byte = 0
    for j in range(8):
        byte = (byte << 1) | bits[i + j]
    data.append(byte)
print(data.decode('ascii', errors='ignore'))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-advanced.md#cross-channel-multi-bit-lsb-steganography-apoorvctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
