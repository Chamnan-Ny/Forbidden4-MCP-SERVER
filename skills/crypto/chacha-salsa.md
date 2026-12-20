---
id: gap-crypto-chacha-salsa
name: ChaCha/Salsa20 issues
description: Inspect ChaCha/Salsa20 nonce reuse and keystream structure.
category: crypto
triggers: [chacha, salsa20, nonce reuse, stream cipher]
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
depends_on: [crypto-category-overview, challenge-goldeneye-0c9420]
references: [skill:crypto-category-overview, skill:challenge-goldeneye-0c9420]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ChaCha / Salsa20

## Steps

### 1. Parse nonce/ciphertext pairs

```python
import re
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
nonces = re.findall(r"(?:nonce|iv)\s*[=:]\s*([0-9a-fA-F]{8,32})", text)
print("nonces", nonces[:5], "count", len(nonces))
```

### 2. XOR reused keystreams

```python
# If two messages reuse a nonce, XOR their ciphertexts to get the plaintext XOR.
print("Use the parsed nonce/ciphertext pairs; reused nonce leaks plaintext XOR.")
```

## Expected

A reused nonce and plaintext XOR revealing the flag.
