---
id: gap-web-host-header-cache
name: Host header and cache poisoning
description: Test Host/X-Forwarded-Host reflection and cache key confusion.
category: web
triggers: [host header, cache poisoning, x-forwarded-host, vhost]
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
depends_on: [web-category-overview, challenge-web-cache-poisoning-with-an-unkeyed-header-7b74fc]
references: [skill:web-category-overview, skill:challenge-web-cache-poisoning-with-an-unkeyed-header-7b74fc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Host header / cache

## Steps

### 1. Reflect alternate hosts

```bash
for host in evil.example 127.0.0.1 localhost; do
  echo "== $host"
  curl -sS -D - --max-time 10 -H "Host: $host" -H "X-Forwarded-Host: $host" \
    "{target}" -o "{workspace}/host-$host.html" 2>/dev/null | grep -aiE 'location|set-cookie|x-cache'
  grep -aE 'evil.example|127.0.0.1|flag\{' "{workspace}/host-$host.html" 2>/dev/null | head -5
done
```

## Expected

A reflected host in links/redirects or a poisoned cache entry.
