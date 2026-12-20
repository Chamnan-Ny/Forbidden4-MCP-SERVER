---
id: gap-crypto-bleichenbacher
name: RSA Bleichenbacher/padding oracle
description: Model an RSA padding oracle and recover plaintext blocks.
category: crypto
triggers: [bleichenbacher, padding oracle, rsa oracle, pkcs1]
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
depends_on: [crypto-category-overview, cryptohack-d-phi-enc]
references: [skill:crypto-category-overview, skill:cryptohack-d-phi-enc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Bleichenbacher / RSA padding oracle

## Steps

### 1. Inspect the oracle

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1200])
# Identify n, e, ciphertext, and whether the oracle reveals PKCS#1 validity.
```

### 2. Build the interval search

```python
# Implement the standard Bleichenbacher interval updates:
# M = [2B, 3B - 1], then narrow with each oracle response.
# Use exact integer arithmetic and query the oracle only on authorized targets.
print("Use the parsed n/e/c with a padding-validity oracle.")
```

## Expected

Recovered plaintext blocks or the flag from a padding oracle.
