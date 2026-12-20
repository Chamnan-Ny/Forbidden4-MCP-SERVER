---
id: gap-crypto-boneh-durfee
name: Boneh-Durfee
description: Recover small RSA private exponents with the Boneh-Durfee lattice attack.
category: crypto
triggers: [boneh durfee, small d, wiener, rsa]
tools: [python3]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 80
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
# Boneh-Durfee

## Steps

### 1. Parse parameters

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
n = int(re.search(r"\bn\s*=\s*(\d+)", text).group(1))
e = int(re.search(r"\be\s*=\s*(\d+)", text).group(1))
print("bits", n.bit_length(), "e", e, "d bound ~", n.bit_length() // 4)
```

### 2. Run the lattice attack

```bash
# Use a Boneh-Durfee implementation with fpylll/Sage:
# python3 boneh_durfee.py -n <n> -e <e>
echo "Requires fpylll or Sage; use the Herrmann-May lattice construction."
```

## Expected

A small private exponent `d`, then decrypt the ciphertext.
