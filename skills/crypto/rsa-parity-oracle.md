---
id: gap-crypto-rsa-parity-oracle
name: RSA parity oracle
description: Recover RSA plaintext from a least-significant-bit/parity oracle.
category: crypto
triggers: [rsa parity, lsb oracle, parity oracle, oracle]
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
depends_on: [crypto-category-overview, challenge-sunset-1-2bf9c3]
references: [skill:crypto-category-overview, skill:challenge-sunset-1-2bf9c3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RSA parity oracle

## Steps

### 1. Parse parameters

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
n = int(re.search(r"\bn\s*=\s*(\d+)", text).group(1))
e = int(re.search(r"\be\s*=\s*(\d+)", text).group(1))
c = int(re.search(r"\bc\s*=\s*(\d+)", text).group(1))
print("bits", n.bit_length(), "e", e)
```

### 2. Run the interval halving loop

```python
# For each oracle(c * (2^e)^i mod n) response:
#   lower/upper = [0, n], multiply by 2, narrow based on parity.
# Use exact integer arithmetic and only query the authorized oracle.
print("Use the parsed n/e/c and parity oracle to halve the interval.")
```

## Expected

The recovered plaintext or flag from the parity oracle.
