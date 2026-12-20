---
id: gap-reverse-ai-model
name: AI/ONNX/TFLite model reversing
description: Inspect model graphs, constants, and embedded strings.
category: reverse
triggers: [onnx, tflite, model, neural network, ai]
tools: [file, strings, binwalk, python3]
artifacts: [.onnx, .tflite, .pt, .h5]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# AI model reversing

## Steps

### 1. Identify the model

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'onnx|tflite|flag|label|softmax' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

### 2. Inspect raw constants

```python
from pathlib import Path
data = Path(r"{attachment}").read_bytes()
print("size", len(data), "head", data[:64].hex())
print("flag-shaped", b"flag{" in data)
```

## Expected

Model graph constants, labels, or the flag in weights/metadata.
