---
id: gap-crypto-isogeny-code
name: Isogeny and code-based crypto
description: Triage SIDH/isogeny and code-based challenges.
category: crypto
triggers: [isogeny, sidh, code based, mceliece, post quantum]
tools: [python3]
artifacts: [.txt, .json, .py]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-biteme-28e68d]
references: [skill:crypto-category-overview, skill:challenge-biteme-28e68d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Isogeny / code-based

## Steps

### 1. Parse parameters

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:1500])
# Identify the curve/isogeny or code parameters and the leaked data.
```

## Expected

A key recovery or decoding path to the flag.
