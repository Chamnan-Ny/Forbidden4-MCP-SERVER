---
id: gap-crypto-rsa-advanced
name: RSA advanced attacks
description: Attempt Håstad broadcast and inspect RSA parameters for Coppersmith/Wiener-class attacks.
category: crypto
triggers: [rsa, hastad, coppersmith, wiener, common modulus, franklin]
tools: [python3, z3]
artifacts: [.txt, .json, .pem]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-goldeneye-0c9420]
references: [skill:crypto-category-overview, skill:challenge-goldeneye-0c9420]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RSA advanced

## Steps

### 1. Parse parameters and attempt Håstad broadcast

```python
import re
from pathlib import Path

text = Path(r"{attachment}").read_text(errors="ignore")
ns = [int(x) for x in re.findall(r"\bn\s*=\s*(\d+)", text)]
es = [int(x) for x in re.findall(r"\be\s*=\s*(\d+)", text)]
cs = [int(x) for x in re.findall(r"\bc\s*=\s*(\d+)", text)]
print("n", len(ns), "e", len(es), "c", len(cs))

def iroot(value, degree):
    low, high = 0, 1 << ((value.bit_length() + degree - 1) // degree)
    while low < high:
        mid = (low + high) // 2
        if mid ** degree < value:
            low = mid + 1
        else:
            high = mid
    return low

if len(ns) == len(cs) and es and len(ns) >= es[0]:
    from math import prod
    nprod = prod(ns[:es[0]])
    total = 0
    for n, c in zip(ns, cs):
        m = nprod // n
        total = (total + c * m * pow(m, -1, n)) % nprod
    root = iroot(total, es[0])
    if root ** es[0] == total:
        print("hastad", root.to_bytes((root.bit_length() + 7) // 8, "big"))
```

### 2. Check small private exponent / close primes

```python
from math import isqrt
for n in ns[:3]:
    a = isqrt(n)
    if a * a == n:
        print("square", a)
    for delta in range(1, 10000):
        if (a + delta) * (a - delta) == n:
            print("close primes", a - delta, a + delta)
            break
```

## Expected

A small `e` broadcast root, close primes, or parameters for Coppersmith/Wiener.
