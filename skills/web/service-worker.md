---
id: gap-web-service-worker
name: Service worker abuse
description: Test service-worker scope, cache poisoning, and persistent script injection.
category: web
triggers: [service worker, cache, scope, pwa]
tools: [curl, python3]
artifacts: [.js, .html]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-year-of-the-fox-6d9487]
references: [skill:web-category-overview, skill:challenge-year-of-the-fox-6d9487]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Service worker

## Steps

### 1. Inspect worker registration and scope

```bash
curl -sS --max-time 10 "{target}/sw.js" 2>/dev/null | head -c 4000
curl -sS --max-time 10 "{target}/service-worker.js" 2>/dev/null | head -c 4000
grep -RaoE 'serviceWorker|register\(|scope|caches\.' "{workspace}" 2>/dev/null | head -40
```

## Expected

A worker registered from a user-controlled path or a cache-poisoning sink.
