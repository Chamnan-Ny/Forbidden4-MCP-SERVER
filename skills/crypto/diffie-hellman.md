---
id: gap-crypto-diffie-hellman
name: Diffie-Hellman small subgroup
description: Parse DH parameters and test small-subgroup or invalid-public-key attacks.
category: crypto
triggers: [diffie hellman, dh, small subgroup, shared secret]
tools: [python3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, cryptohack-c0ll1d3r]
references: [skill:crypto-category-overview, skill:cryptohack-c0ll1d3r]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Diffie-Hellman

## Steps

### 1. Parse parameters

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
for name in ("p", "g", "A", "B", "gx", "gy"):
    values = re.findall(rf"\b{name}\s*=\s*(\d+)", text)
    if values:
        print(name, values[0])
```

### 2. Compute candidate shared secrets

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
p = int(re.search(r"\bp\s*=\s*(\d+)", text).group(1))
g = int(re.search(r"\bg\s*=\s*(\d+)", text).group(1))
A = int(re.search(r"\b(?:A|gy)\s*=\s*(\d+)", text).group(1))
for private in (0, 1, 2, 3):
    try:
        print(private, pow(A, private, p))
    except Exception as exc:
        print(private, exc)
```

## Expected

A small-subgroup public key or a shared secret that decrypts the flag.
