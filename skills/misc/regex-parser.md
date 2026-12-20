---
id: gap-misc-regex-parser
name: Regex and parser abuse
description: Test catastrophic backtracking and parser differentials in input validators.
category: misc
triggers: [regex, parser, redos, backtracking]
tools: [python3]
artifacts: [.py, .js, .txt]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-dog-8b2afb]
references: [skill:misc-category-overview, skill:challenge-dog-8b2afb]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Regex / parser

## Steps

### 1. Find the validation pattern

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
for line in text.splitlines():
    if "re." in line or "regex" in line.lower():
        print(line[:300])
```

### 2. Test ReDoS candidates

```python
import re
import time
patterns = [r"(a+)+$", r"^(a|aa)+$", r"(.*a){20}"]
for pattern in patterns:
    start = time.time()
    try:
        re.match(pattern, "a" * 24 + "!")
    except Exception as exc:
        print(pattern, exc)
    print(pattern, round(time.time() - start, 3))
```

## Expected

A slow pattern, parser differential, or bypass that reveals the flag.
