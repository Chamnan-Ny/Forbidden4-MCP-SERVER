---
id: gap-stego-whitespace-text
name: Whitespace and zero-width text stego
description: Extract trailing spaces/tabs and zero-width characters from text and decode them.
category: stego
triggers: [whitespace, zero width, text stego, invisible]
tools: [python3]
artifacts: [.txt, .md, .html, .py]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-the-impossible-challenge-909654]
references: [skill:stego-category-overview, skill:challenge-the-impossible-challenge-909654]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Whitespace / zero-width

## Steps

### 1. Extract and decode

```python
import re
from pathlib import Path

text = Path(r"{attachment}").read_bytes().decode("utf-8", "ignore")
bits = []
for line in text.splitlines():
    match = re.search(r"[ \t]+$", line)
    if match:
        bits.extend("1" if ch == "\t" else "0" for ch in match.group(0))
zero = {"\u200b": "0", "\u200c": "1", "\u200d": "0", "\ufeff": "1"}
bits.extend(zero[ch] for ch in text if ch in zero)
print("bits", len(bits))
for offset in range(8):
    chunk = bits[offset:]
    out = bytearray()
    for i in range(0, len(chunk) - 7, 8):
        out.append(int("".join(chunk[i:i + 8]), 2))
    printable = bytes(b for b in out if 32 <= b < 127 or b in (10, 13, 9))
    if len(printable) > 4:
        print(offset, printable[:400])
```

## Expected

A decoded message or flag from invisible/trailing characters.
