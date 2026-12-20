---
id: gap-crypto-eddsa-bls
name: EdDSA and BLS issues
description: Inspect EdDSA/BLS signatures for nonce, subgroup, and aggregation flaws.
category: crypto
triggers: [eddsa, bls, signature, subgroup]
tools: [python3, cryptography]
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
# EdDSA / BLS

## Steps

### 1. Inspect signatures

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1200])
# Check nonce derivation, subgroup membership, and aggregation domain separation.
```

## Expected

A forged signature or a recovered key/flag.
