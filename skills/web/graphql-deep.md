---
id: gap-web-graphql-deep
name: GraphQL batching and auth bypass
description: Test aliases, batching, field suggestions, and authorization gaps after introspection.
category: web
triggers: [graphql, batching, aliases, authorization]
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
depends_on: [web-category-overview, challenge-sessions-12fa91]
references: [skill:web-category-overview, skill:challenge-sessions-12fa91]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# GraphQL deep

## Steps

### 1. Query hidden fields and aliases

```bash
curl -sS --max-time 10 -X POST -H 'Content-Type: application/json' \
  --data '{"query":"{__schema{types{name fields{name}}}}"}' "{target}" 2>/dev/null | head -c 4000
curl -sS --max-time 10 -X POST -H 'Content-Type: application/json' \
  --data '{"query":"{a:__typename b:__typename}"}' "{target}" 2>/dev/null | head -c 2000
```

### 2. Batch mutations/queries

```bash
curl -sS --max-time 10 -X POST -H 'Content-Type: application/json' \
  --data '[{"query":"{__typename}"},{"query":"{__schema{queryType{name}}}"}]' \
  "{target}" 2>/dev/null | head -c 3000
```

## Expected

An unauthenticated field, batched bypass, or admin-only data.
