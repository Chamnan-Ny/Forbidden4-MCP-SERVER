---
id: gap-crypto-aes-gcm-nonce
name: AES-GCM nonce reuse
description: Detect repeated GCM nonces and recover XOR relationships between plaintexts.
category: crypto
triggers: [aes gcm, nonce reuse, gcm, xor]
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
depends_on: [crypto-category-overview, cryptohack-oofbleck]
references: [skill:crypto-category-overview, skill:cryptohack-oofbleck]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# AES-GCM nonce reuse

## Steps

### 1. Parse nonce/ciphertext pairs

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
nonces = re.findall(r"(?:nonce|iv)\s*[=:]\s*([0-9a-fA-F]{16,64})", text)
cts = re.findall(r"(?:ct|ciphertext)\s*[=:]\s*([0-9a-fA-F]{16,})", text)
print("nonces", len(nonces), "cts", len(cts))
seen = {}
for index, nonce in enumerate(nonces):
    if nonce in seen:
        print("reused", nonce, seen[nonce], index)
    seen[nonce] = index
if len(cts) >= 2:
    a, b = bytes.fromhex(cts[0]), bytes.fromhex(cts[1])
    print("xor", bytes(x ^ y for x, y in zip(a, b))[:200])
```

## Expected

A reused nonce and XOR of two plaintexts, revealing the flag or keystream.
