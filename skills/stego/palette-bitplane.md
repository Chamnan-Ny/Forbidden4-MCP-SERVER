---
id: gap-stego-palette-bitplane
name: Palette and bit-plane stego
description: Inspect palette order and bit planes for hidden text or images.
category: stego
triggers: [palette, bit plane, lsb, indexed image]
tools: [python3, PIL]
artifacts: [.png, .gif, .bmp]
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# Palette / bit-plane

## Steps

### 1. Extract palette and bit planes

```python
from pathlib import Path
from PIL import Image
image = Image.open(r"{attachment}")
print(image.mode, image.size)
if image.mode == "P":
    palette = image.getpalette() or []
    print("palette", palette[:48])
    print("indices", list(image.getdata())[:80])
rgb = image.convert("RGB")
for bit in range(8):
    values = [((r >> bit) & 1) for r, g, b in list(rgb.getdata())[:200]]
    print("bit", bit, "".join(str(v) for v in values)[:120])
```

## Expected

An ordered palette, hidden index sequence, or bit-plane payload.
