---
id: gap-crypto-franklin-reiter
name: Franklin-Reiter related-message attack
description: Recover related RSA plaintexts with a shared modulus and linear relation.
category: crypto
triggers: [franklin reiter, related message, rsa, polynomial]
tools: [python3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-network-services-355438]
references: [skill:crypto-category-overview, skill:challenge-network-services-355438]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Franklin-Reiter

## Steps

### 1. Parse the two ciphertexts and relation

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
n = int(re.search(r"\bn\s*=\s*(\d+)", text).group(1))
e = int(re.search(r"\be\s*=\s*(\d+)", text).group(1))
c1 = int(re.search(r"\bc1\s*=\s*(\d+)", text).group(1))
c2 = int(re.search(r"\bc2\s*=\s*(\d+)", text).group(1))
print("n/e/c1/c2", n.bit_length(), e, c1.bit_length(), c2.bit_length())
```

### 2. Build the polynomial GCD

```python
# For m2 = a*m1 + b, compute gcd(x^e - c1, (a*x+b)^e - c2) over Z_n[x].
# Use sympy/sage or a custom polynomial GCD implementation.
print("Use polynomial GCD over Z_n; the linear root is m1.")
```

## Expected

The shared plaintext root `m1`, then the flag.
