---
id: gap-osint-phone
name: Phone number OSINT
description: Normalize a phone number and gather public carrier/region metadata.
category: osint
triggers: [phone, number, carrier, osint]
tools: [python3, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Phone OSINT

## Steps

### 1. Normalize and inspect

```python
import re
number = "{target}"
digits = re.sub(r"[^0-9+]", "", number)
print("normalized", digits)
print("country_code", digits[:3] if digits.startswith("+") else "unknown")
print("length", len(digits))
```

### 2. Search public references

```bash
curl -sS --max-time 10 "https://www.google.com/search?q=%22{target}%22" 2>/dev/null | grep -aoE '<h3[^>]*>.*</h3>' | head -5
```

## Expected

Carrier/region clues or public pages linking the number to an identity.
