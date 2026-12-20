---
id: gap-crypto-ecc-invalid-curve
name: ECC invalid curve
description: Test invalid-curve point injection when the implementation does not validate points.
category: crypto
triggers: [ecc, invalid curve, point validation, small subgroup]
tools: [python3]
artifacts: [.txt, .py]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-cowsay-e6ebb5]
references: [skill:crypto-category-overview, skill:challenge-cowsay-e6ebb5]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ECC invalid curve

## Steps

### 1. Inspect curve parameters and point handling

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1200])
# Identify whether the code checks that the input point is on the curve.
# Try points on a weak curve with the same a/field but small-order b.
```

## Expected

A point that leaks bits of the private key through the shared secret.
