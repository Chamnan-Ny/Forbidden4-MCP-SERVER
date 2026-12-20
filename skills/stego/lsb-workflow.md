---
id: gap-stego-lsb-workflow
name: Image LSB extraction
description: Extract LSB planes from RGB/RGBA images with bit-order and channel variants.
category: stego
triggers: [lsb, least significant bit, image stego, pixels]
tools: [python3, PIL]
artifacts: [.png, .bmp, .tif, .tiff]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# LSB workflow

## Steps

### 1. Extract bit planes

```python
from PIL import Image
image = Image.open(r"{attachment}").convert("RGBA")
pixels = list(image.getdata())
for channel in range(4):
    for order in ("lsb", "msb"):
        bits = []
        for pixel in pixels:
            bits.append((pixel[channel] >> (0 if order == "lsb" else 7)) & 1)
        out = bytearray()
        for i in range(0, len(bits) - 7, 8):
            out.append(int("".join(str(b) for b in bits[i:i + 8]), 2))
        text = bytes(b for b in out if 32 <= b < 127)
        if len(text) > 8:
            print(channel, order, text[:300])
```

## Expected

A readable payload or flag in one channel/bit-order combination.
