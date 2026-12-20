---
id: gap-stego-dna-encoding
name: DNA and encoding stego
description: Decode DNA/base/morse/zero-width encodings and nested text layers.
category: stego
triggers: [dna, encoding, morse, base, zero width]
tools: [python3, strings]
artifacts: [.txt, .fasta, .seq]
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# DNA / encoding

## Steps

### 1. Normalize and decode

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
text = re.sub(r"[^ACGTacgt]", "", text).upper()
print("dna length", len(text))
for mapping in ({"A": "00", "C": "01", "G": "10", "T": "11"},
                {"A": "0", "C": "1", "G": "0", "T": "1"}):
    bits = "".join(mapping[ch] for ch in text)
    out = bytearray(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))
    print(mapping, bytes(b for b in out if 32 <= b < 127)[:200])
```

### 2. Scan strings

```bash
strings -a "{attachment}" | grep -aE 'flag|morse|dna|base' | head -40
```

## Expected

A decoded DNA/base bitstream or the flag.
