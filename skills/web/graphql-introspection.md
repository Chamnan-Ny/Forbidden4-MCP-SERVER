---
name: graphql-introspection
description: Query a GraphQL endpoint for its schema, descriptions, and hidden flag fields.
category: web
triggers: [graphql, introspection, schema, api, graphql endpoint]
tools: [curl, grep]
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: tested
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-finding-a-hidden-graphql-endpoint-4d0ed1]
references: [skill:web-category-overview, skill:challenge-finding-a-hidden-graphql-endpoint-4d0ed1]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# GraphQL introspection

Use when the target exposes GraphQL or mentions an API schema.

## Steps

### 1. Send an introspection query

```bash
url="{target}"
case "$url" in
  */graphql) ;;
  *) url="${url%/}/graphql" ;;
esac
printf 'endpoint=%s\n' "$url"
curl -sS --max-time 20 -X POST \
  -H 'Content-Type: application/json' \
  --data '{"query":"{__schema{types{name description fields{name}}}}"}' \
  "$url" | tee "{workspace}/graphql-schema.json" | head -c 12000
```

### 2. Scan descriptions and field names

```bash
grep -aE 'flag|ctf|secret|token|password|\{' "{workspace}/graphql-schema.json" 2>/dev/null | head -60 || true
```

### 3. Probe common hidden fields

```bash
for field in flag secret token admin; do
  curl -sS --max-time 10 -X POST -H 'Content-Type: application/json' \
    --data "{\"query\":\"{ $field }\"}" "$url" 2>/dev/null | head -c 2000
  echo
done
```

## Expected

The schema description or a field value contains the flag.

## Failure modes

- Introspection disabled: probe `__type(name:"Query")`, field suggestions, and aliases.
- Endpoint path differs: try `/graphql`, `/api/graphql`, `/v1/graphql`.
- Auth required: reuse the challenge session cookie or bearer token.
