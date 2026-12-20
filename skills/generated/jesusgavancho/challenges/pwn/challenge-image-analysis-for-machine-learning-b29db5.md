---
id: challenge-image-analysis-for-machine-learning-b29db5
name: Image Analysis for Machine Learning
description: In advance, load an image using Pillow (PIL).
category: pwn
triggers: [image analysis for machine learning, general, unknown, image, analysis, machine, learning]
tools: []
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-fabf314f96ee
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Image Analysis for Machine Learning

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-fabf314f96ee.json` (`TECH-18899A2576AEC738`)
**Source validation:** `imported`

## When to use

- Image Analysis for Machine Learning
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```python
import numpy as np
from PIL import Image

img = Image.open("example.png")
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```python
# Filename
img.filename

# Image information
img.info

# Image format (PNG, JPG, etc.)
img.format

# Color mode (RPG, CMYK, etc.)
img.mode

# Image size
img.size

# Bytes
img.tobytes()

# Pixels
np.array(img.getdata())
```

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```python
import matplotlib.pyplot as plt

plt.imshow(img)
plt.axis('off') # Turn off axis and labels
plt.show()
```

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```python
img1 = img.resize((128, 128))
print(img1.tobytes())
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```python
# Convert image to bytes
bytes = img.tobytes()

key = 2 # specify the XOR key

xored = []
for byte in bytes:
	xored.append(byte ^ key)
xored_np = np.array(xored)
print(xored_np)
```

## Placeholders to review

`PIL`, `RPG`, `CMYK`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
