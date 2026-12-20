---
id: gap-web-http3
name: HTTP/3 and QUIC probing
description: Check HTTP/3/QUIC support and alternate-protocol behavior.
category: web
triggers: [http3, quic, alt-svc, udp 443]
tools: [curl, openssl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 78
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-0xssrf-6f7794]
references: [skill:web-category-overview, skill:challenge-0xssrf-6f7794]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# HTTP/3 / QUIC

## Steps

### 1. Check Alt-Svc and QUIC

```bash
curl -sS -I --max-time 10 "{target}" 2>/dev/null | grep -iE 'alt-svc|http/3|quic'
command -v curl >/dev/null && curl --version | head -2
```

### 2. Try HTTP/3 explicitly

```bash
curl -sS -I --http3 --max-time 10 "{target}" 2>&1 | head -20
```

## Expected

HTTP/3 advertised/enabled, or a protocol downgrade path.
