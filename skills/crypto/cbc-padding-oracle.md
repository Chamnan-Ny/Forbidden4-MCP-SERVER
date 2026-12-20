---
id: gap-crypto-cbc-padding-oracle
name: CBC bit-flip and padding oracle
description: Split a ciphertext into AES blocks and prepare CBC bit-flip/padding-oracle probes.
category: crypto
triggers: [cbc, padding oracle, bit flip, aes, block cipher]
tools: [python3, openssl, xxd]
artifacts: [.bin, .enc, .dat]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, cryptohack-oofbleck]
references: [skill:crypto-category-overview, skill:cryptohack-oofbleck]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# CBC / padding oracle

## Steps

### 1. Inspect block structure

```python
from pathlib import Path

data = Path(r"{attachment}").read_bytes()
print("bytes", len(data), "blocks", len(data) // 16)
for index in range(0, min(len(data), 256), 16):
    block = data[index:index + 16]
    print(index, block.hex(), "".join(chr(b) if 32 <= b < 127 else "." for b in block))
```

### 2. Test OpenSSL CBC if key/IV are known

```bash
openssl enc -d -aes-128-cbc -K KEY_HEX -iv IV_HEX -in "{attachment}" 2>&1 | head -c 4000
```

## Expected

Repeated blocks, a controllable IV/prefix, or a decrypted plaintext/flag.
