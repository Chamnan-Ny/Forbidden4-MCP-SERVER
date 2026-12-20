---
id: gap-stego-png-palette-key
name: PNG palette-sampling key
description: Extract a key or payload from pixels sampled on a rotated grid and classified against a small palette.
category: stego
triggers: [png, palette, stego, sampling grid, image key, catalogue]
tools: [python3, pillow, tshark]
artifacts: [.png, .jpg, .jpeg]
requires: [attachment]
auto: true
trusted: true
priority: 87
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# PNG palette-sampling key

Use this when the malware downloads a normal-looking catalogue image and uses
it as key material. The image is not LSB-only: pixels at computed positions are
classified into 2-4 palette colors, giving 1-2 bits per sample.

## Steps

### 1. Find the sampling code in the stage-2 disassembly

Look for `math.radians`, `cos`/`sin`, `divmod`, `round`, a 3x3 neighborhood
sum, and a short palette of RGB tuples. Record the exact constants: count,
multiplier/offset/modulus, columns, step, origin, center, rotation, colors, and
bits per pick.

### 2. Reproduce the sampler

```python
from PIL import Image
import math, collections

image = Image.open("{attachment}").convert("RGB")
px = image.load()
colors = [(178,34,52),(242,238,228),(36,62,130),(28,110,72)]
angle = math.radians(-5.7)
cs, sn = math.cos(angle), math.sin(angle)
value = 0
hist = collections.Counter()

for n in range(128):
    row, col = divmod((n*397 + 11) % 1024, 32)
    u = -240 + (col + 0.5) * 15
    v = -240 + (row + 0.5) * 15
    x = round(322 + u*cs - v*sn)
    y = round(316 + u*sn + v*cs)
    total = [0, 0, 0]
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            pixel = px[x+dx, y+dy]
            for j in range(3):
                total[j] += pixel[j]
    mean = [item / 9 for item in total]
    index = min(range(len(colors)), key=lambda k: sum((mean[j]-colors[k][j])**2 for j in range(3)))
    hist[index] += 1
    value = (value << 2) | index

print(value.to_bytes(32, "big").hex())
print(hist)
```

A balanced histogram (roughly equal classes) confirms the geometry. A dominant
class usually means the rotation/origin is off.

### 3. Feed the bytes into the KDF

The 32-byte result is usually concatenated with a PRNG salt and the hostname,
hashed with SHA-256, and used as an XOR stream key. See `prng-seed-recovery`.

## Expected

A fixed-length byte string (often 16/32 bytes) that unlocks the malware stage.

## Failure modes

- Wrong colors: sample the exact palette from the code; do not auto-quantize.
- Wrong rotation: try unrotated coordinates or the opposite sign.
- Wrong neighborhood: use 1x1, 3x3, or the code's exact kernel.
