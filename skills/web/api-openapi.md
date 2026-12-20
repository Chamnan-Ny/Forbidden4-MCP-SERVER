---
id: gap-web-api-openapi
name: API and OpenAPI discovery
description: Find OpenAPI/Swagger documents and enumerate documented endpoints.
category: web
triggers: [api, openapi, swagger, rest]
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
depends_on: [web-category-overview, challenge-idor-4f38c3]
references: [skill:web-category-overview, skill:challenge-idor-4f38c3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# API / OpenAPI

## Steps

### 1. Find schema files

```bash
for path in openapi.json swagger.json api-docs v3/api-docs .well-known/openapi.json; do
  echo "== $path"
  curl -sS --max-time 10 "{target}/$path" 2>/dev/null | head -c 3000
  echo
done
```

### 2. Extract paths

```bash
curl -sS --max-time 10 "{target}/openapi.json" 2>/dev/null \
  | grep -aoE '"/[^"]+"' | sort -u | head -80
```

## Expected

A schema with hidden/admin endpoints, parameters, or example secrets.
