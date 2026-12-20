---
id: gap-web-csrf-probe
name: CSRF and origin-check probe
description: Test state-changing endpoints for missing CSRF tokens and weak Origin/Referer checks.
category: web
triggers: [csrf, cross site request forgery, origin, referer]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 83
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-reset-forgotten-password-bypass-fd5104]
references: [skill:web-category-overview, skill:challenge-reset-forgotten-password-bypass-fd5104]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# CSRF probe

## Steps

### 1. Send a cross-origin state-changing request

```bash
curl -sS -D "{workspace}/csrf-headers.txt" -o "{workspace}/csrf-body.txt" \
  -X POST -H 'Origin: https://evil.example' -H 'Referer: https://evil.example/' \
  --data 'action=update&value=csrf-test' "{target}" 2>/dev/null || true
cat "{workspace}/csrf-headers.txt" | head -20
```

### 2. Look for token/origin enforcement

```bash
grep -aiE 'csrf|origin|referer|forbidden|invalid' \
  "{workspace}/csrf-headers.txt" "{workspace}/csrf-body.txt" 2>/dev/null | head -30
```

## Expected

The action succeeds without a token, or the server only checks a spoofable
header.
