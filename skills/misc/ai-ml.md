---
id: gap-misc-ai-ml
name: AI/ML adversarial challenges
description: Inspect ML models/datasets and test adversarial or poisoning paths.
category: misc
triggers: [ai, ml, adversarial, model, poisoning]
tools: [python3, strings, binwalk]
artifacts: [.onnx, .pt, .tflite, .csv, .npy]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-dog-8b2afb]
references: [skill:misc-category-overview, skill:challenge-dog-8b2afb]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# AI / ML

## Steps

### 1. Identify the model/data

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'onnx|pytorch|tensorflow|label|flag' | head -60
```

### 2. Inspect tensors/arrays

```python
from pathlib import Path
data = Path(r"{attachment}").read_bytes()
print("size", len(data), "flag", b"flag{" in data)
print(data[:64].hex())
```

## Expected

A model artifact, poisoned label, or the flag.
