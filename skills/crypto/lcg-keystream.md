---
id: gap-crypto-lcg-keystream
name: LCG keystream recovery
description: Recover an LCG keystream from challenge parameters and decrypt a sealed file.
category: crypto
triggers: [lcg, keystream, seed, multiplier, increment, oracle]
tools: [python3]
artifacts: [.enc, .bin, .dat]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-biteme-28e68d]
references: [skill:crypto-category-overview, skill:challenge-biteme-28e68d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# LCG keystream

## Steps

### 1. Parse constants and decrypt

```python
import re
from pathlib import Path

description = r"""{description}"""

def number(name):
    match = re.search(rf"{name}\s*=\s*(0x[0-9a-fA-F]+|\d+)", description)
    return int(match.group(1), 0) if match else None

seed = number("seed")
A = number("A")
C = number("C")
print("seed", seed, "A", A, "C", C)
if seed is not None and A is not None and C is not None:
    state = seed & 0xffffffff
    stream = bytearray()
    for _ in range(256):
        state = (A * state + C) & 0xffffffff
        stream.append((state >> 16) & 0xff)
    raw = Path(r"{attachment}").read_bytes()
    try:
        text = raw.decode("ascii").strip()
        if len(text) % 2 == 0 and re.fullmatch(r"[0-9a-fA-F]+", text):
            raw = bytes.fromhex(text)
    except Exception:
        pass
    plain = bytes(a ^ b for a, b in zip(raw, stream))
    print("plain", plain)
```

## Expected

The decrypted flag or a printable LCG keystream plaintext.
