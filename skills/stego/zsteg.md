---
id: gap-stego-zsteg
name: zsteg LSB and bit-plane extraction
description: Enumerate PNG/BMP bit planes, extract LSB payloads, and fall back to a Python bit-plane reader.
category: stego
triggers: [zsteg, lsb, bit plane, png, bmp, steganography]
tools: [zsteg, python3, pillow, numpy]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 74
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
# zsteg LSB and bit-plane extraction

## Steps

### 1. Run every built-in bit plane

```bash
zsteg -a "{attachment}" 2>&1 | head -80
```

Look for `text:`, `file:`, or long base64/hex strings. Pay attention to `b1,rgb,lsb,xy` (the usual LSB order) and `b1,r,msb,xy`.

### 2. Target a specific plane

```bash
zsteg -E "b1,rgb,lsb,xy" "{attachment}" > "{workspace}/lsb.bin" 2>/dev/null
file "{workspace}/lsb.bin"
strings -a -n 6 "{workspace}/lsb.bin" | head -40
```

Try `b2`, `b4`, `r`, `g`, `b`, `a`, `msb`, `lsb`, `xy`, `yx`, and `XY` if the default returns noise.

### 3. Python fallback

```python
from PIL import Image
import numpy as np

im = np.array(Image.open("{attachment}").convert("RGB"))
for channel, name in [(0, "r"), (1, "g"), (2, "b")]:
    bits = (im[:, :, channel] & 1).flatten()
    data = np.packbits(bits).tobytes()
    print(name, data[:80])
```

For a payload with a header, search the packed bytes for `PK`, `%PDF`, `\x89PNG`, or a flag prefix.

## Expected

A decoded payload, embedded file, or flag string from one of the bit planes.
