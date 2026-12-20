# CTF Forensics - Image Steganography - JPEG Unused Quantization Table LSB Steganography (EHAX 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C2730CFC45585E17`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-unused-quantization-table-lsb-steganography-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Jpeg Soul): "Insignificant" hint points to least significant bits in JPEG quantization tables (DQT). JPEG can embed DQT tables (ID 2, 3) that are never referenced by frame markers — invisible to renderers but carry hidden data.

## Concept

Apply the documented JPEG Unused Quantization Table LSB Steganography (EHAX 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented JPEG Unused Quantization Table LSB Steganography (EHAX 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- (Jpeg Soul): "Insignificant" hint points to least significant bits in JPEG quantization tables (DQT). JPEG can embed DQT tables (ID 2, 3) that are never referenced by frame markers
- JPEG Unused Quantization Table LSB Steganography (EHAX 2026)

## Tools

python

## Phases

### analysis: Recognize JPEG Unused Quantization Table LSB Steganography (EHAX 2026)

(Jpeg Soul): "Insignificant" hint points to least significant bits in JPEG quantization tables (DQT). JPEG can embed DQT tables (ID 2, 3) that are never referenced by frame markers — invisible to renderers but carry hidden data.

### exploitation: JPEG Unused Quantization Table LSB Steganography (EHAX 2026)

Apply the documented jpeg unused quantization table lsb steganography (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image

img = Image.open('challenge.jpg')

# Access quantization tables (PIL exposes them as dict)
# Standard: tables 0 (luminance) and 1 (chrominance)
# Hidden: tables 2, 3 (unreferenced by SOF marker)
qtables = img.quantization

bits = []
for table_id in sorted(qtables.keys()):
    if table_id >= 2:  # Unused tables
        table = qtables[table_id]
        for i in range(64):  # 8x8 = 64 values per DQT
            bits.append(table[i] & 1)  # Extract LSB

# Convert bits to ASCII
flag = ''
for i in range(0, len(bits) - 7, 8):
    byte = int(''.join(str(b) for b in bits[i:i+8]), 2)
    if 32 <= byte <= 126:
        flag += chr(byte)
print(flag)
```

### analysis: JPEG Unused Quantization Table LSB Steganography (EHAX 2026) (implementation 2)

Apply the documented jpeg unused quantization table lsb steganography (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
# Parse JPEG manually to find all DQT markers (0xFFDB)
data = open('challenge.jpg', 'rb').read()
pos = 0
while pos > 4) & 0x0F  # 0=8-bit, 1=16-bit
        values = list(dqt_data[1:65]) if precision == 0 else []
        print(f"DQT table {table_id}: {values[:8]}...")
        pos += 2 + length
    else:
        pos += 1
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#jpeg-unused-quantization-table-lsb-steganography-ehax-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
