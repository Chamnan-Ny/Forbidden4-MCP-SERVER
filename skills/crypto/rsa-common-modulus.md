---
id: gap-crypto-rsa-common-modulus
name: RSA common modulus
description: Recover a message encrypted under the same modulus with coprime exponents.
category: crypto
triggers: [rsa, common modulus, coprime exponents]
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
depends_on: [crypto-category-overview, challenge-allsignspoint2pwnage-6941e6]
references: [skill:crypto-category-overview, skill:challenge-allsignspoint2pwnage-6941e6]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RSA common modulus

## Steps

### 1. Parse parameters and combine

```python
import re
from math import gcd
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore")
n = int(re.search(r"\bn\s*=\s*(\d+)", text).group(1))
e1 = int(re.search(r"\be1\s*=\s*(\d+)", text).group(1))
e2 = int(re.search(r"\be2\s*=\s*(\d+)", text).group(1))
c1 = int(re.search(r"\bc1\s*=\s*(\d+)", text).group(1))
c2 = int(re.search(r"\bc2\s*=\s*(\d+)", text).group(1))
if gcd(e1, e2) == 1:
    def egcd(a, b):
        if b == 0:
            return 1, 0, a
        x, y, g = egcd(b, a % b)
        return y, x - (a // b) * y, g
    a, b, _ = egcd(e1, e2)
    m = (pow(c1, a, n) * pow(c2, b, n)) % n
    print(m.to_bytes((m.bit_length() + 7) // 8, "big"))
```

## Expected

The shared plaintext or flag.
