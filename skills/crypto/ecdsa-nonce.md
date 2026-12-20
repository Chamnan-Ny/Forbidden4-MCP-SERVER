---
id: gap-crypto-ecdsa-nonce
name: ECDSA nonce reuse
description: Detect repeated ECDSA nonces and recover the private key from two signatures.
category: crypto
triggers: [ecdsa, nonce reuse, r s z, signature]
tools: [python3, z3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-cybench-target-report-missingbits-3c180d]
references: [skill:crypto-category-overview, skill:challenge-cybench-target-report-missingbits-3c180d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ECDSA nonce reuse

## Steps

### 1. Parse signatures and detect repeated r

```python
import re
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore")
pairs = [(int(r), int(s)) for r, s in re.findall(r"r\s*=\s*(\d+).*?s\s*=\s*(\d+)", text, re.S)]
print("signatures", len(pairs))
seen = {}
for index, (r, s) in enumerate(pairs):
    if r in seen:
        print("repeated r", r, "at", seen[r], index)
    seen[r] = index
print("n", re.findall(r"(?:n|order)\s*=\s*(\d+)", text)[:3])
```

### 2. Recover k and d if two signatures share r

```python
from pathlib import Path
import re

text = Path(r"{attachment}").read_text(errors="ignore")
pairs = [(int(r), int(s)) for r, s in re.findall(r"r\s*=\s*(\d+).*?s\s*=\s*(\d+)", text, re.S)]
zs = [int(z) for z in re.findall(r"z\s*=\s*(\d+)", text)]
n_match = re.search(r"(?:n|order)\s*=\s*(\d+)", text)
if len(pairs) >= 2 and zs and n_match:
    (r1, s1), (r2, s2) = pairs[0], pairs[1]
    n = int(n_match.group(1))
    if r1 == r2 and s1 != s2:
        k = ((zs[0] - zs[1]) * pow(s1 - s2, -1, n)) % n
        d = ((s1 * k - zs[0]) * pow(r1, -1, n)) % n
        print("k", k, "d", d)
```

## Expected

A repeated `r` reveals `k`, then the private key `d`; use `d` to sign or decrypt.
