---
id: gap-web-cors
name: CORS misconfiguration
description: Test permissive Access-Control-Allow-Origin and credential combinations.
category: web
triggers: [cors, access-control-allow-origin, cross origin]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-alfred-9f40ef]
references: [skill:web-category-overview, skill:challenge-alfred-9f40ef]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# CORS

## Steps

### 1. Test reflected origins

```bash
for origin in "https://evil.example" "null" "https://{target}.evil.example"; do
  echo "== $origin"
  curl -sS -D - --max-time 10 -H "Origin: $origin" "{target}" -o /dev/null 2>/dev/null \
    | grep -aiE 'access-control-allow-origin|access-control-allow-credentials'
done
```

### 2. Check credentialed responses

```bash
curl -sS --max-time 10 -H "Origin: https://evil.example" -H "Cookie: test=1" "{target}" 2>/dev/null | head -c 2000
```

## Expected

A reflected origin with credentials enabled, exposing authenticated data.
