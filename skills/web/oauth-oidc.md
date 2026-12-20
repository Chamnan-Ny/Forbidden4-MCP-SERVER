---
id: gap-web-oauth-oidc
name: OAuth and OIDC redirect abuse
description: Inspect OIDC metadata and test redirect_uri, state, and token handling.
category: web
triggers: [oauth, oidc, redirect_uri, authorization]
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
depends_on: [web-category-overview, challenge-hackpark-73195d]
references: [skill:web-category-overview, skill:challenge-hackpark-73195d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# OAuth / OIDC

## Steps

### 1. Fetch metadata

```bash
curl -sS --max-time 10 "{target}/.well-known/openid-configuration" 2>/dev/null | head -c 4000
```

### 2. Test redirect and state handling

```bash
for redirect in "https://evil.example" "{target}/../evil" "http://127.0.0.1"; do
  echo "== $redirect"
  curl -sS -D - --max-time 10 -G \
    --data-urlencode "client_id=test" \
    --data-urlencode "redirect_uri=$redirect" \
    --data-urlencode "response_type=code" \
    --data-urlencode "scope=openid" \
    "{target}" -o /dev/null 2>/dev/null | grep -aiE 'location|error'
done
```

## Expected

An open redirect, missing state validation, or a token leak.
