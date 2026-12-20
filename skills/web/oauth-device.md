---
id: gap-web-oauth-device
name: OAuth device-code and redirect chains
description: Test device authorization, redirect_uri tricks, and token exchange.
category: web
triggers: [oauth device, device code, redirect chain, token]
tools: [curl, python3]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-elyasuuuuu-s-portfolio-official-write-up-cc45af]
references: [skill:web-category-overview, skill:challenge-elyasuuuuu-s-portfolio-official-write-up-cc45af]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# OAuth device flow

## Steps

### 1. Discover endpoints

```bash
curl -sS --max-time 10 "{target}/.well-known/oauth-authorization-server" 2>/dev/null | head -c 4000
```

### 2. Start the device flow

```bash
curl -sS --max-time 10 -X POST -d 'client_id=test&scope=openid' "{target}/device_authorization" 2>/dev/null | head -c 2000
```

## Expected

A device code/user code, weak redirect validation, or a token leak.
