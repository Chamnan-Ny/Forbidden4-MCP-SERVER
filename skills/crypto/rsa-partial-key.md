---
id: gap-crypto-rsa-partial-key
name: RSA partial key recovery
description: Recover RSA factors from partial private-key bits or close-prime leakage.
category: crypto
triggers: [rsa, partial key, partial d, close primes, coppersmith]
tools: [python3, z3]
artifacts: [.txt, .json, .pem]
requires: [attachment]
auto: true
trusted: true
priority: 82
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
# RSA partial key

## Steps

### 1. Parse known bits/factors

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
for name in ("n", "e", "d", "p", "q"):
    values = re.findall(rf"\b{name}\s*=\s*(\d+)", text)
    if values:
        print(name, values[0], "bits", int(values[0]).bit_length())
```

### 2. Test close primes / small factors

```python
import re
from math import gcd, isqrt
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
n = int(re.search(r"\bn\s*=\s*(\d+)", text).group(1))
a = isqrt(n)
for delta in range(1, 200000):
    if (a + delta) * (a - delta) == n:
        print("close primes", a - delta, a + delta)
        break
for small in range(2, 100000):
    if n % small == 0:
        print("small factor", small)
        break
```

## Expected

Recovered factors, then decrypt the ciphertext and read the flag.
