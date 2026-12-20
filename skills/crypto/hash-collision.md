---
id: gap-crypto-hash-collision
name: Hash collision and length checks
description: Compare digest implementations and test truncated/colliding hash checks.
category: crypto
triggers: [hash collision, md5, sha1, length extension]
tools: [python3]
artifacts: [.py, .js, .txt]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-john-the-ripper-cc5028]
references: [skill:crypto-category-overview, skill:challenge-john-the-ripper-cc5028]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [hashlib]
---
# Hash collision

## Steps

### 1. Compare implementations

```python
import hashlib
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:800])
for algo in ("md5", "sha1", "sha256"):
    print(algo, hashlib.new(algo, text.encode()).hexdigest())
```

### 2. Check truncation/comparison

```bash
grep -RaoE 'md5|sha1|substr|slice|==|compare' "{attachment}" 2>/dev/null | head -40
```

## Expected

A truncated comparison, known collision pair, or length-extension path.
