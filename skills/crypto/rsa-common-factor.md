---
id: gap-crypto-rsa-common-factor
name: RSA common factor
description: Recover factors shared across multiple RSA moduli with GCD.
category: crypto
triggers: [rsa, common factor, gcd, shared prime]
tools: [python3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-ctfd-target-report-compromised-identity-545bc7]
references: [skill:crypto-category-overview, skill:challenge-ctfd-target-report-compromised-identity-545bc7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RSA common factor

## Steps

### 1. Parse moduli and compute GCDs

```python
import re
from math import gcd
from pathlib import Path

ns = [int(x) for x in re.findall(r"\bn\s*=\s*(\d+)", Path(r"{attachment}").read_text(errors="ignore"))]
for i in range(len(ns)):
    for j in range(i + 1, len(ns)):
        factor = gcd(ns[i], ns[j])
        if 1 < factor < ns[i]:
            print("shared", i, j, factor)
```

## Expected

A shared prime, then decrypt the corresponding ciphertext.
