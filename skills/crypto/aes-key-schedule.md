---
id: gap-crypto-aes-key-schedule
name: AES key-schedule weaknesses
description: Inspect AES key schedule and related-key/weak-key conditions.
category: crypto
triggers: [aes key schedule, related key, aes, weak key]
tools: [python3, Crypto]
artifacts: [.txt, .json]
requires: [attachment]
auto: true
trusted: true
priority: 79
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
# AES key schedule

## Steps

### 1. Parse key/ciphertext

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
keys = re.findall(r"(?:key|k)\s*[=:]\s*([0-9a-fA-F]{16,64})", text)
print("keys", len(keys), [len(k) for k in keys[:5]])
```

### 2. Check related keys

```python
from Crypto.Cipher import AES
# Test whether a related key or a known key schedule offset decrypts the data.
print("Use pycryptodome AES with the parsed key/ciphertext pairs.")
```

## Expected

A weak/related key schedule or the decrypted flag.
